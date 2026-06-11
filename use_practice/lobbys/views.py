from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import check_password, make_password
from datetime import datetime, date, timedelta
from django.db.models import Count
import calendar
import random
from django.utils import timezone
from .models import Users, Lobbys, LobbyTypes, Roles, RulePacks, QuestionPacks, LobbyConfigs, UserStatistics, LobbyResults, Questions

TOURNAMENT_MAX_ATTEMPTS = {
    'Ежедневный турнир': 777,
    'Еженедельный турнир': 777,
    'Ежемесячный турнир': 777,
    'Ежегодный турнир': 777,
}

# ============ Утилиты для очистки лобби ============

def cleanup_stale_lobbies():
    """Удаляет лобби, которые висят в статусе waiting более час"""
    stale_time = timezone.now() - timedelta(hours=1)
    stale_lobbies = Lobbys.objects.filter(
        status='waiting',
        created_at__lt=stale_time,
        lobby_type__name__in=['Открытое лобби', 'Закрытое лобби']
    )
    stale_lobbies.update(status='cancelled')


# ============ Утилиты для турниров ============

def get_tournament_status(lobby_type):
    now = timezone.now()
    
    # Добавь эту строку — получить список лобби
    all_lobbies = Lobbys.objects.filter(
        lobby_type=lobby_type,
        started_at__isnull=False
    ).order_by('started_at')
    
    # Проверяем активные и будущие лобби
    for lobby in all_lobbies:
        start_dt = lobby.started_at
        end_dt = start_dt + timedelta(hours=24)
        
        if start_dt <= now <= end_dt:
            # Турнир активен
            if lobby.status != 'active':
                lobby.status = 'active'
                lobby.save()
            return 'active', start_dt, end_dt
        elif now < start_dt:
            # Турнир в будущем
            if lobby.status != 'waiting':
                lobby.status = 'waiting'
                lobby.save()
            return 'upcoming', start_dt, end_dt
    
    # Если нет активных или будущих — ищем finished для перезапуска
    finished_lobby = Lobbys.objects.filter(
        lobby_type=lobby_type,
        status='finished',
        started_at__isnull=False
    ).order_by('-started_at').first()
    
    if finished_lobby:
        start_dt = finished_lobby.started_at
        end_dt = start_dt + timedelta(hours=24)
        finished_lobby.status = 'active'
        finished_lobby.started_at = now  # Обновляем время на текущее
        finished_lobby.save()
        return 'active', now, now + timedelta(hours=24)
    
    # Создаём новый турнир
    check_and_create_tournaments()
    return 'upcoming', None, None


def get_tournament_theme(lobby_type):
    """Возвращает тему турнира из связанного question_pack"""
    tournament_lobby = Lobbys.objects.filter(
        lobby_type=lobby_type,
        lobby_type__name__in=['Ежедневный турнир', 'Еженедельный турнир', 'Ежемесячный турнир', 'Ежегодный турнир']
    ).order_by('started_at').first()
    
    if tournament_lobby and tournament_lobby.lobby_config:
        try:
            question_pack = tournament_lobby.lobby_config.question_pack
            if question_pack and question_pack.name:
                return question_pack.name
        except:
            pass
    
    return 'История России'


def format_time_remaining(end_datetime):
    """Форматирует оставшееся время до окончания"""
    if not end_datetime:
        return None
    now = timezone.now()
    if now > end_datetime:
        return "Завершён"
    remaining = end_datetime - now
    hours = remaining.seconds // 3600
    minutes = (remaining.seconds % 3600) // 60
    if remaining.days > 0:
        return f"{remaining.days}д {hours}ч"
    elif hours > 0:
        return f"{hours}ч {minutes}м"
    else:
        return f"{minutes}м"


def format_start_info(start_datetime):
    """Форматирует информацию о начале"""
    if not start_datetime:
        return None
    now = timezone.now()
    if now > start_datetime:
        return "Идёт сейчас"
    delta = start_datetime - now
    hours = delta.seconds // 3600
    minutes = (delta.seconds % 3600) // 60
    if delta.days > 0:
        return f"Начнётся через {delta.days}д {hours}ч"
    elif hours > 0:
        return f"Начнётся через {hours}ч {minutes}м"
    else:
        return f"Начнётся через {minutes}м"


def can_participate_in_tournament(user, lobby_type):
    """Проверяет, может ли пользователь участвовать в турнире"""
    
    # Получаем максимальное количество попыток из словаря
    max_attempts = TOURNAMENT_MAX_ATTEMPTS.get(lobby_type.name, 1)
    
    # Проверка уровня квалификации (если нужно)
    try:
        user_stat = UserStatistics.objects.get(user=user)
    except UserStatistics.DoesNotExist:
        user_stat = UserStatistics.objects.create(user=user, allowed_tournament_level=1)
    
    tournament_level = {
        'Ежедневный турнир': 1,
        'Еженедельный турнир': 2,
        'Ежемесячный турнир': 3,
        'Ежегодный турнир': 4,
    }.get(lobby_type.name, 1)
    
    if user_stat.allowed_tournament_level < tournament_level:
        return False, f'Требуется уровень квалификации {tournament_level} (ваш уровень: {user_stat.allowed_tournament_level})', 0
    
    # Считаем сколько попыток уже использовано
    used_attempts = LobbyResults.objects.filter(
        lobby__lobby_type=lobby_type,
        user=user
    ).count()
    
    remaining_attempts = max_attempts - used_attempts
    
    if used_attempts >= max_attempts:
        return False, f'Вы использовали все {max_attempts} попытки. Осталось: 0', remaining_attempts
    
    return True, f'Можно участвовать. Осталось попыток: {remaining_attempts}', remaining_attempts


# ============ Авторизация ============

def login_view(request):
    if request.method == 'POST':
        nickname = request.POST.get('nickname')
        password = request.POST.get('password')
        
        try:
            user = Users.objects.get(nickname=nickname)
            if check_password(password, user.password):
                request.session['user_id'] = user.id
                request.session['user_name'] = user.nickname
                request.session['user_role'] = user.role.role_name
                
                messages.success(request, f'Добро пожаловать, {user.nickname}!')
                return redirect('lobbys:index')
            else:
                messages.error(request, 'Неверный пароль')
        except Users.DoesNotExist:
            messages.error(request, 'Пользователь не найден')
    
    return render(request, 'lobbys/login.html')


def logout_view(request):
    request.session.flush()
    messages.info(request, 'Вы вышли из системы')
    return redirect('lobbys:login')


def register_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        surname = request.POST.get('surname')
        nickname = request.POST.get('nickname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        
        if password != password2:
            messages.error(request, 'Пароли не совпадают')
            return render(request, 'lobbys/register.html')
        
        if Users.objects.filter(nickname=nickname).exists():
            messages.error(request, 'Пользователь с таким никнеймом уже существует')
            return render(request, 'lobbys/register.html')
        
        if Users.objects.filter(email=email).exists():
            messages.error(request, 'Пользователь с таким email уже существует')
            return render(request, 'lobbys/register.html')
        
        role = Roles.objects.get(role_name='Авторизированный пользователь')
        
        user = Users.objects.create(
            name=name,
            surname=surname,
            nickname=nickname,
            email=email,
            password=make_password(password),
            role=role
        )
        
        request.session['user_id'] = user.id
        request.session['user_name'] = user.nickname
        request.session['user_role'] = user.role.role_name
        
        messages.success(request, f'Добро пожаловать, {user.nickname}! Регистрация прошла успешно')
        return redirect('lobbys:index')
    
    return render(request, 'lobbys/register.html')


# ============ Главная страница ============

def index_view(request):
    cleanup_stale_lobbies()
    
    tournament_names = ['Ежедневный турнир', 'Еженедельный турнир', 'Ежемесячный турнир', 'Ежегодный турнир']
    tournaments = []
    
    for name in tournament_names:
        try:
            lobby_type = LobbyTypes.objects.get(name=name)
            theme = get_tournament_theme(lobby_type)
            
            # Получаем статус и время через единую функцию
            status, start_dt, end_dt = get_tournament_status(lobby_type)
            
            if status == 'active':
                time_info = format_time_remaining(end_dt)
            elif status == 'upcoming' and start_dt:
                time_info = format_start_info(start_dt)
            else:
                time_info = 'Следующий турнир ещё не объявлен'
            
            can_participate = True
            disabled_reason = None
            remaining_attempts = 0
            best_result = None
            
            if 'user_id' in request.session:
                user = Users.objects.get(id=request.session['user_id'])
                if status == 'active':
                    can_participate, disabled_reason, remaining_attempts = can_participate_in_tournament(user, lobby_type)
                best_result = get_best_result(user, lobby_type)
            
            tournaments.append({
                'id': lobby_type.id,
                'name': lobby_type.name,
                'theme': theme,
                'status': status,
                'time_info': time_info,
                'can_participate': can_participate,
                'disabled_reason': disabled_reason,
                'remaining_attempts': remaining_attempts,
                'best_score': best_result['score'] if best_result else None,
                'best_correct': best_result['correct'] if best_result else None,
            })
        except LobbyTypes.DoesNotExist:
            tournaments.append({
                'id': None,
                'name': name,
                'theme': 'История России',
                'status': 'upcoming',
                'time_info': 'Следующий турнир ещё не объявлен',
                'can_participate': False,
                'disabled_reason': None,
                'remaining_attempts': 0,
                'best_score': None,
                'best_correct': None,
            })
    
    context = {
        'is_authenticated': 'user_id' in request.session,
        'user_name': request.session.get('user_name', 'Гость'),
        'user_role': request.session.get('user_role', 'guest'),
        'tournaments': tournaments,
    }
    return render(request, 'lobbys/index.html', context)


# ============ Лобби ============

def lobby_detail_view(request, lobby_id):
    lobby = get_object_or_404(Lobbys, id=lobby_id)
    
    if lobby.status == 'cancelled':
        messages.warning(request, 'Это лобби было отменено')
        return redirect('lobbys:index')
    
    if lobby.status == 'finished':
        context = {
            'is_authenticated': 'user_id' in request.session,
            'user_name': request.session.get('user_name', 'Гость'),
            'user_role': request.session.get('user_role', 'guest'),
            'lobby': lobby,
            'is_finished': True,
        }
        return render(request, 'lobbys/lobby_detail.html', context)
    
    joined_lobbies = request.session.get('joined_lobbies', [])
    is_in_lobby = lobby.id in joined_lobbies
    
    context = {
        'is_authenticated': 'user_id' in request.session,
        'user_name': request.session.get('user_name', 'Гость'),
        'user_role': request.session.get('user_role', 'guest'),
        'lobby': lobby,
        'is_creator': lobby.user.id == request.session.get('user_id'),
        'is_in_lobby': is_in_lobby,
        'is_finished': False,
    }
    return render(request, 'lobbys/lobby_detail.html', context)


def join_lobby_view(request, lobby_id):
    lobby = get_object_or_404(Lobbys, id=lobby_id)
    
    if lobby.status != 'waiting':
        messages.error(request, 'Это лобби уже недоступно для присоединения')
        return redirect('lobbys:index')
    
    if lobby.password:
        if request.method == 'POST':
            password = request.POST.get('password')
            if lobby.password != password:
                messages.error(request, 'Неверный пароль')
                return redirect('lobbys:lobby_detail', lobby_id=lobby.id)
        else:
            return render(request, 'lobbys/enter_password.html', {'lobby': lobby})
    
    if 'user_id' not in request.session:
        request.session['pending_lobby_id'] = lobby.id
        messages.info(request, 'Для участия в лобби необходимо войти в систему')
        return redirect('lobbys:login')
    
    joined_lobbies = request.session.get('joined_lobbies', [])
    if lobby.id not in joined_lobbies:
        joined_lobbies.append(lobby.id)
        request.session['joined_lobbies'] = joined_lobbies
    
    messages.success(request, f'Вы присоединились к лобби "{lobby.lobby_name}"')
    return redirect('lobbys:lobby_detail', lobby_id=lobby.id)


def leave_lobby_view(request, lobby_id):
    if 'user_id' not in request.session:
        messages.error(request, 'Необходимо войти в систему')
        return redirect('lobbys:login')
    
    lobby = get_object_or_404(Lobbys, id=lobby_id)
    user_id = request.session['user_id']
    
    joined_lobbies = request.session.get('joined_lobbies', [])
    if lobby.id in joined_lobbies:
        joined_lobbies.remove(lobby.id)
        request.session['joined_lobbies'] = joined_lobbies
    
    if lobby.user.id == user_id:
        lobby.status = 'cancelled'
        lobby.save()
        messages.info(request, f'Лобби "{lobby.lobby_name}" закрыто создателем')
    else:
        messages.info(request, f'Вы вышли из лобби "{lobby.lobby_name}"')
    
    return redirect('lobbys:index')


def create_lobby_view(request):
    if request.method != 'POST':
        return redirect('lobbys:index')
    
    if 'user_id' not in request.session:
        messages.error(request, 'Необходимо войти в систему')
        return redirect('lobbys:login')
    
    lobby_name = request.POST.get('lobby_name')
    lobby_type_id = request.POST.get('lobby_type_id')
    
    if not lobby_name:
        messages.error(request, 'Укажите название лобби')
        return redirect('lobbys:index')
    
    try:
        user = Users.objects.get(id=request.session['user_id'])
        lobby_type = LobbyTypes.objects.get(id=lobby_type_id)
        
        if lobby_type_id == '6':
            password = request.POST.get('password', '')
            if not password:
                messages.error(request, 'Для закрытого лобби укажите пароль')
                return redirect('lobbys:index')
        else:
            password = ''
        
        default_rule_pack = RulePacks.objects.first()
        default_question_pack = QuestionPacks.objects.first()
        
        config = LobbyConfigs.objects.create(
            rule_pack=default_rule_pack,
            question_pack=default_question_pack
        )
        
        lobby = Lobbys.objects.create(
            user=user,
            lobby_name=lobby_name,
            password=password,
            lobby_type=lobby_type,
            lobby_config=config,
            status='waiting',
            created_at=timezone.now(),
            started_at=None
        )
        
        joined_lobbies = request.session.get('joined_lobbies', [])
        if lobby.id not in joined_lobbies:
            joined_lobbies.append(lobby.id)
            request.session['joined_lobbies'] = joined_lobbies
        
        messages.success(request, f'Лобби "{lobby_name}" создано!')
        return redirect('lobbys:lobby_detail', lobby_id=lobby.id)
        
    except Exception as e:
        messages.error(request, f'Ошибка при создании лобби: {str(e)}')
    
    return redirect('lobbys:index')


def start_lobby_view(request, lobby_id):
    if 'user_id' not in request.session:
        messages.error(request, 'Необходимо войти в систему')
        return redirect('lobbys:login')
    
    lobby = get_object_or_404(Lobbys, id=lobby_id)
    user_id = request.session['user_id']
    
    if lobby.user.id != user_id:
        messages.error(request, 'Только создатель лобби может начать игру')
        return redirect('lobbys:lobby_detail', lobby_id=lobby.id)
    
    if lobby.status != 'waiting':
        messages.error(request, 'Игра уже начата или завершена')
        return redirect('lobbys:lobby_detail', lobby_id=lobby.id)
    
    lobby.status = 'active'
    lobby.started_at = timezone.now()
    lobby.save()
    
    messages.success(request, f'Игра в лобби "{lobby.lobby_name}" началась!')
    return redirect('lobbys:lobby_detail', lobby_id=lobby.id)


def finish_lobby_view(request, lobby_id):
    if 'user_id' not in request.session:
        return redirect('lobbys:login')
    
    lobby = get_object_or_404(Lobbys, id=lobby_id)
    user_id = request.session['user_id']
    
    user = Users.objects.get(id=user_id)
    is_admin = user.role.role_name == 'Администратор'
    
    if lobby.user.id != user_id and not is_admin:
        messages.error(request, 'У вас нет прав для завершения этой игры')
        return redirect('lobbys:lobby_detail', lobby_id=lobby.id)
    
    if lobby.status == 'active':
        lobby.status = 'finished'
        lobby.save()
        messages.success(request, f'Игра в лобби "{lobby.lobby_name}" завершена')
    else:
        messages.warning(request, 'Игра не была активна')
    
    return redirect('lobbys:index')


def cancel_lobby_view(request, lobby_id):
    if 'user_id' not in request.session:
        return redirect('lobbys:login')
    
    lobby = get_object_or_404(Lobbys, id=lobby_id)
    user_id = request.session['user_id']
    
    if lobby.user.id != user_id:
        messages.error(request, 'Только создатель может отменить лобби')
        return redirect('lobbys:lobby_detail', lobby_id=lobby.id)
    
    lobby.status = 'cancelled'
    lobby.save()
    
    joined_lobbies = request.session.get('joined_lobbies', [])
    if lobby.id in joined_lobbies:
        joined_lobbies.remove(lobby.id)
        request.session['joined_lobbies'] = joined_lobbies
    
    messages.info(request, f'Лобби "{lobby.lobby_name}" отменено')
    return redirect('lobbys:index')


# ============ Турниры ============

def join_tournament_view(request, tournament_id):
    if 'user_id' not in request.session:
        request.session['pending_tournament_id'] = tournament_id
        messages.info(request, 'Для участия в турнире необходимо войти в систему')
        return redirect('lobbys:login')
    
    user_id = request.session['user_id']
    user = Users.objects.get(id=user_id)
    lobby_type = get_object_or_404(LobbyTypes, id=tournament_id)
    
    status, start_dt, end_dt = get_tournament_status(lobby_type)
    if status != 'active':
        messages.error(request, 'Турнир в данный момент не активен')
        return redirect('lobbys:index')
    
    can_participate, reason, remaining = can_participate_in_tournament(user, lobby_type)
    if not can_participate:
        messages.error(request, reason)
        return redirect('lobbys:index')
    
    tournament_lobby = Lobbys.objects.filter(
        lobby_type=lobby_type,
    ).exclude(status__in=['finished', 'cancelled']).order_by('started_at').first()
    
    if not tournament_lobby:
        messages.error(request, 'Турнирное лобби не найдено')
        return redirect('lobbys:index')
    
    # Проверяем, есть ли уже незавершённая попытка
    existing_attempt = LobbyResults.objects.filter(
        lobby=tournament_lobby,
        user=user,
        finished_at__isnull=True
    ).first()
    
    if not existing_attempt:
        LobbyResults.objects.create(
            lobby=tournament_lobby,
            user=user,
            finished_at=None,
            user_place=None,
            user_score=0,
            ranking=None
        )
    
    messages.success(request, f'Вы присоединились к турниру "{lobby_type.name}"! Осталось попыток: {remaining - 1}')
    return redirect('lobbys:play_tournament', lobby_id=tournament_lobby.id)


def play_tournament_view(request, lobby_id):
    if 'user_id' not in request.session:
        return redirect('lobbys:login')
    
    lobby = get_object_or_404(Lobbys, id=lobby_id)
    user = Users.objects.get(id=request.session['user_id'])
    
    # Проверяем, активен ли турнир
    if lobby.status != 'active':
        messages.error(request, 'Турнир не активен')
        return redirect('lobbys:index')
    
    # Получаем текущую попытку (незавершённую)
    current_attempt = LobbyResults.objects.filter(
        lobby=lobby,
        user=user,
        finished_at__isnull=True
    ).first()
    
    if not current_attempt:
        messages.error(request, 'У вас нет активной попытки в этом турнире')
        return redirect('lobbys:index')
    
    # Ключи сессии
    session_key_questions = f'questions_{lobby.id}_{user.id}'
    session_key_index = f'question_index_{lobby.id}_{user.id}'
    session_key_answers = f'user_answers_{lobby.id}_{user.id}'
    
    # Генерируем вопросы один раз
    if session_key_questions not in request.session:
        if lobby.lobby_config and lobby.lobby_config.question_pack:
            question_pack = lobby.lobby_config.question_pack
            questions = list(Questions.objects.filter(
                questionlists__question_pack=question_pack
            ).distinct())
        else:
            questions = list(Questions.objects.all())
        
        random.shuffle(questions)
        
        # Сохраняем в сессию
        request.session[session_key_questions] = [
            (q.id, q.text, q.image, q.correct_answer, float(q.difficulty)) 
            for q in questions
        ]
        request.session[session_key_index] = 0
        request.session[session_key_answers] = []
    
    # Восстанавливаем вопросы
    questions_data = request.session[session_key_questions]
    current_question_index = request.session[session_key_index]
    user_answers = request.session[session_key_answers]
    
    # Класс-обёртка для вопроса
    class TempQuestion:
        def __init__(self, data):
            self.id = data[0]
            self.text = data[1]
            self.image = data[2]
            self.correct_answer = data[3]
            self.difficulty = data[4]
    
    questions = [TempQuestion(q) for q in questions_data]
    
    # Если игра завершена (все вопросы отвечены)
    if current_question_index >= len(questions):
        total_score = sum(a.get('points_earned', 0) for a in user_answers)
        correct_count = sum(1 for a in user_answers if a.get('is_correct', False))
        
        # Сохраняем результат пользователя
        current_attempt.user_score = total_score
        current_attempt.user_place = 0
        current_attempt.finished_at = timezone.now()
        if hasattr(current_attempt, 'correct_answers'):
            current_attempt.correct_answers = correct_count
            current_attempt.wrong_answers = len(questions) - correct_count
        current_attempt.save()
        update_user_statistics(user.id)
        # Очищаем сессию
        request.session.pop(session_key_questions, None)
        request.session.pop(session_key_index, None)
        request.session.pop(session_key_answers, None)
        
        messages.success(request, f'Турнир завершён! Вы набрали {total_score} очков')
        return redirect('lobbys:index')
    
    # Текущий вопрос
    current_question = questions[current_question_index]
    
    # Определяем отображение
    show_text = current_question.text and current_question.text.strip()
    show_image = current_question.image and current_question.image.strip()
    
    if request.method == 'POST':
        user_answer = request.POST.get('answer', '').strip().upper()
        time_spent = float(request.POST.get('time_spent', 0))
        
        is_correct = (user_answer == current_question.correct_answer.upper().strip())
        
        difficulty = float(current_question.difficulty) if current_question.difficulty else 1.0
        points = difficulty - time_spent * 0.01
        points = round(max(0.1, points), 2)
        
        if not is_correct:
            points = 0
        
        user_answers.append({
            'question_id': current_question.id,
            'question_text': current_question.text,
            'user_answer': user_answer,
            'correct_answer': current_question.correct_answer,
            'is_correct': is_correct,
            'time_spent': time_spent,
            'points_earned': points,
        })
        
        request.session[session_key_answers] = user_answers
        request.session[session_key_index] = current_question_index + 1
        
        # Обновляем статистику вопроса
        question = Questions.objects.get(id=current_question.id)
        question.total_attempts = (question.total_attempts or 0) + 1
        if is_correct:
            question.correct_attempts = (question.correct_attempts or 0) + 1
        if question.total_attempts > 0:
            question.correct_percentage = (question.correct_attempts / question.total_attempts * 100)
        question.save()
        
        return redirect('lobbys:play_tournament', lobby_id=lobby.id)
    
    context = {
        'is_authenticated': True,
        'user_name': request.session.get('user_name', ''),
        'user_role': request.session.get('user_role', ''),
        'lobby': lobby,
        'question': current_question,
        'question_number': current_question_index + 1,
        'total_questions': len(questions),
        'show_text': show_text,
        'show_image': show_image,
        'user_answers': user_answers,
        'time_limit': 30,
    }
    return render(request, 'lobbys/play_tournament.html', context)

def user_lobbies_view(request):
    """Страница со списком пользовательских лобби (временная заглушка)"""
    context = {
        'is_authenticated': 'user_id' in request.session,
        'user_name': request.session.get('user_name', 'Гость'),
        'user_role': request.session.get('user_role', 'guest'),
        'under_construction': True,  # флаг для заглушки
    }
    return render(request, 'lobbys/user_lobbies.html', context)

def get_best_result(user, lobby_type):
    current_tournament = Lobbys.objects.filter(
        lobby_type=lobby_type,
        status='active',
        started_at__isnull=False
    ).order_by('started_at').first()
    
    if not current_tournament:
        return None
    
    results = LobbyResults.objects.filter(
        lobby=current_tournament,
        user=user,
        finished_at__isnull=False
    ).order_by('-user_score')
    
    if results.exists():
        best = results.first()
        return {
            'score': float(best.user_score) if best.user_score else 0,
            'correct': best.correct_answers if hasattr(best, 'correct_answers') else 0,
            'wrong': best.wrong_answers if hasattr(best, 'wrong_answers') else 0,
            'finished_at': best.finished_at,
        }
    return None


def get_remaining_attempts(user, lobby_type):
    """Возвращает количество оставшихся попыток"""
    max_attempts = TOURNAMENT_MAX_ATTEMPTS.get(lobby_type.name, 1)
    
    used_attempts = LobbyResults.objects.filter(
        lobby__lobby_type=lobby_type,
        user=user
    ).count()
    
    return max(0, max_attempts - used_attempts)


def can_participate_in_tournament(user, lobby_type):
    max_attempts = TOURNAMENT_MAX_ATTEMPTS.get(lobby_type.name, 1)
    
    # Находим текущий активный турнир
    current_tournament = Lobbys.objects.filter(
        lobby_type=lobby_type,
        status='active',
        started_at__isnull=False
    ).order_by('started_at').first()
    
    if not current_tournament:
        return False, 'Нет активного турнира', 0
    
    # Считаем попытки ТОЛЬКО в этом конкретном турнирном лобби
    used_attempts = LobbyResults.objects.filter(
        lobby=current_tournament,
        user=user,
        finished_at__isnull=False  # только завершённые попытки
    ).count()
    
    remaining_attempts = max_attempts - used_attempts
    
    # Проверка уровня
    try:
        user_stat = UserStatistics.objects.get(user=user)
    except UserStatistics.DoesNotExist:
        user_stat = UserStatistics.objects.create(user=user, allowed_tournament_level=1)
    
    tournament_level = {
        'Ежедневный турнир': 1,
        'Еженедельный турнир': 2,
        'Ежемесячный турнир': 3,
        'Ежегодный турнир': 4,
    }.get(lobby_type.name, 1)
    
    if user_stat.allowed_tournament_level != tournament_level:
        return False, f'Требуется точный уровень квалификации {tournament_level}', 0
    
    if used_attempts >= max_attempts:
        return False, f'Вы использовали все {max_attempts} попытки в этом турнире', 0
    
    return True, f'Осталось попыток: {remaining_attempts}', remaining_attempts

def get_next_tournament_date(lobby_type_name, current_start_date=None):
    """Возвращает дату следующего турнира на основе типа"""
    today = timezone.now().date()
    
    if lobby_type_name == 'Ежедневный турнир':
        # Ежедневный, кроме воскресенья
        next_date = today + timedelta(days=1)
        # Если завтра воскресенье — пропускаем
        if next_date.weekday() == 6:  # воскресенье
            next_date = next_date + timedelta(days=1)
        return datetime.combine(next_date, datetime.min.time().replace(hour=12))
    
    elif lobby_type_name == 'Еженедельный турнир':
        # По воскресеньям
        days_ahead = 6 - today.weekday()
        if days_ahead <= 0:
            days_ahead += 7
        next_sunday = today + timedelta(days=days_ahead)
        return datetime.combine(next_sunday, datetime.min.time().replace(hour=12))
    
    elif lobby_type_name == 'Ежемесячный турнир':
        # Последний день месяца
        last_day = calendar.monthrange(today.year, today.month)[1]
        if today.day >= last_day:
            # Переходим на следующий месяц
            next_month = today.replace(day=1) + timedelta(days=32)
            last_day = calendar.monthrange(next_month.year, next_month.month)[1]
            next_date = next_month.replace(day=last_day)
        else:
            next_date = today.replace(day=last_day)
        return datetime.combine(next_date, datetime.min.time().replace(hour=12))
    
    elif lobby_type_name == 'Ежегодный турнир':
        # 1 июня
        year = today.year
        june_first = date(year, 6, 1)
        if today > june_first:
            june_first = date(year + 1, 6, 1)
        return datetime.combine(june_first, datetime.min.time().replace(hour=12))
    
    return None

def create_next_tournament(lobby_type):
    """Создаёт следующий турнир для указанного типа"""
    next_start_date = get_next_tournament_date(lobby_type.name)
    
    if not next_start_date:
        return None
    
    # Получаем конфигурацию (используем ту же, что и у предыдущего)
    last_lobby = Lobbys.objects.filter(lobby_type=lobby_type).order_by('-started_at').first()
    config = last_lobby.lobby_config if last_lobby else LobbyConfigs.objects.first()
    
    if not config:
        return None
    
    # Проверяем, не создан ли уже турнир на эту дату
    existing = Lobbys.objects.filter(
        lobby_type=lobby_type,
        started_at__date=next_start_date.date()
    ).exists()
    
    if existing:
        return None
    
    # Создаём турнир
    lobby = Lobbys.objects.create(
        user_id=1,  # Администратор
        lobby_name=f"{lobby_type.name}",
        password='',
        lobby_type=lobby_type,
        lobby_config=config,
        status='waiting',
        started_at=next_start_date
    )
    
    return lobby


def check_and_create_tournaments():
    tournament_names = ['Ежедневный турнир', 'Еженедельный турнир', 'Ежемесячный турнир', 'Ежегодный турнир']
    now = timezone.now()
    
    for name in tournament_names:
        try:
            lobby_type = LobbyTypes.objects.get(name=name)
            
            # Проверяем активные лобби
            active_lobbies = Lobbys.objects.filter(
                lobby_type=lobby_type,
                status='active',
                started_at__isnull=False
            )
            
            # Завершаем просроченные
            for lobby in active_lobbies:
                end_dt = lobby.started_at + timedelta(hours=24)
                if end_dt < now:
                    lobby.status = 'finished'
                    lobby.save()
                    recalculate_question_difficulties(lobby_type)
            
            # Проверяем, есть ли waiting или active турниры
            has_upcoming = Lobbys.objects.filter(
                lobby_type=lobby_type,
                status__in=['waiting', 'active'],
                started_at__isnull=False
            ).exists()
            
            # Если нет — создаём новый
            if not has_upcoming:
                create_next_tournament(lobby_type)
                
        except LobbyTypes.DoesNotExist:
            pass

def recalculate_question_difficulties(lobby_type):
    questions = Questions.objects.all()
    updated_count = 0
    
    for q in questions:
        if q.total_attempts and q.total_attempts > 0:
            correct_percent = (q.correct_attempts / q.total_attempts) * 100
            old_diff = q.difficulty
            new_diff = round(10 - (correct_percent / 10), 1)
            new_diff = max(0.5, min(10.0, new_diff))
            
            print(f"Вопрос {q.id}: верных={correct_percent:.1f}%, {old_diff} → {new_diff}")
            
            if new_diff != old_diff:
                q.difficulty = new_diff
                q.save()
                updated_count += 1
    return updated_count

def profile_view(request):
    """Страница профиля пользователя (временная заглушка)"""
    if 'user_id' not in request.session:
        messages.error(request, 'Необходимо войти в систему')
        return redirect('lobbys:login')
    
    user = Users.objects.get(id=request.session['user_id'])
    
    context = {
        'is_authenticated': True,
        'user_name': request.session.get('user_name', ''),
        'user_role': request.session.get('user_role', ''),
        'user': user,
        'under_construction': True,
    }
    return render(request, 'lobbys/profile.html', context)

# ============ Утилиты для обновления статистики пользователей ============

def update_user_statistics(user_id):
    """
    Обновляет статистику пользователя на основе завершённых попыток.
    Подсчитывает только уникальные турниры (не количество попыток).
    """
    # 1. Подсчёт уникальных завершённых турниров (один турнир = одно лобби)
    unique_tournaments = LobbyResults.objects.filter(
        user_id=user_id,
        finished_at__isnull=False,
        lobby__lobby_type__name__in=[
            'Ежедневный турнир', 'Еженедельный турнир',
            'Ежемесячный турнир', 'Ежегодный турнир'
        ]
    ).values('lobby_id').distinct().count()
    
    # 2. Подсчёт побед (1-е место) по типам турниров
    wins_by_type = LobbyResults.objects.filter(
        user_id=user_id,
        user_place=1,
        finished_at__isnull=False,
        lobby__lobby_type__name__in=[
            'Ежедневный турнир', 'Еженедельный турнир',
            'Ежемесячный турнир', 'Ежегодный турнир'
        ]
    ).values('lobby__lobby_type__name').annotate(
        wins_count=Count('id')
    )
    
    wins_dict = {}
    for item in wins_by_type:
        wins_dict[item['lobby__lobby_type__name']] = item['wins_count']
    
    # 3. Обновление или создание записи в user_statistics
    stats, created = UserStatistics.objects.get_or_create(user_id=user_id)
    stats.total_tournaments_played = unique_tournaments
    stats.daily_tournament_wins = wins_dict.get('Ежедневный турнир', 0)
    stats.weekly_tournament_wins = wins_dict.get('Еженедельный турнир', 0)
    stats.monthly_tournament_wins = wins_dict.get('Ежемесячный турнир', 0)
    stats.yearly_tournament_wins = wins_dict.get('Ежегодный турнир', 0)
    stats.save()
    
    return unique_tournaments


def update_all_users_statistics():
    """Обновляет статистику для всех пользователей"""
    all_users = Users.objects.all()
    for user in all_users:
        update_user_statistics(user.id)
    return all_users.count()