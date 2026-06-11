from django.db import models
from django.contrib.auth.hashers import check_password

# Create your models here.

class Roles(models.Model):
    role_name = models.CharField(max_length=255)
    
    class Meta:
        db_table = 'roles'
        verbose_name = 'Роль'
        verbose_name_plural = 'Роли'
    
    def __str__(self):
        return self.role_name if self.role_name else f"Роль #{self.id}"


class Users(models.Model):
    name = models.CharField(max_length=50)
    surname = models.CharField(max_length=255)
    father_name = models.CharField(max_length=255, blank=True, null=True)
    nickname = models.CharField(max_length=50, unique=True)
    email = models.CharField(max_length=255, unique=True)
    password = models.CharField(max_length=255)
    role = models.ForeignKey(Roles, on_delete=models.CASCADE, db_column='role_id')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'users'
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
    
    def __str__(self):
        return self.nickname if self.nickname else f"Пользователь #{self.id}"
    
    def set_password(self, raw_password):
        self.password = make_password(raw_password)
    
    def check_password(self, raw_password):
        return check_password(raw_password, self.password)


class Achievements(models.Model):
    name = models.CharField(max_length=777)
    description = models.CharField(max_length=777)
    requirement = models.IntegerField()
    
    class Meta:
        db_table = 'achievements'
        verbose_name = 'Достижение'
        verbose_name_plural = 'Достижения'
    
    def __str__(self):
        return self.name if self.name else f"Достижение #{self.id}"


class UserAchievements(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE, db_column='user_id')
    achievement = models.ForeignKey(Achievements, on_delete=models.CASCADE, db_column='achievement_id')
    date_earned = models.DateField()
    
    class Meta:
        db_table = 'user_achievements'
        verbose_name = 'Достижение пользователя'
        verbose_name_plural = 'Достижения пользователей'
    
    def __str__(self):
        user_name = self.user.nickname if self.user and self.user.nickname else f"User {self.user_id}"
        achievement_name = self.achievement.name if self.achievement and self.achievement.name else f"Achievement {self.achievement_id}"
        return f"{user_name} - {achievement_name}"


class LobbyTypes(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    
    class Meta:
        db_table = 'lobby_types'
        verbose_name = 'Тип лобби'
        verbose_name_plural = 'Типы лобби'
    
    def __str__(self):
        return self.name if self.name else f"Тип лобби #{self.id}"


class RulePacks(models.Model):
    name = models.TextField()
    
    class Meta:
        db_table = 'rule_packs'
        verbose_name = 'Пакет правил'
        verbose_name_plural = 'Пакеты правил'
    
    def __str__(self):
        return self.name if self.name else f"Пакет правил #{self.id}"


class QuestionPacks(models.Model):
    name = models.TextField()
    
    class Meta:
        db_table = 'question_packs'
        verbose_name = 'Пакет вопросов'
        verbose_name_plural = 'Пакеты вопросов'
    
    def __str__(self):
        return self.name if self.name else f"Пакет вопросов #{self.id}"


class LobbyConfigs(models.Model):
    rule_pack = models.ForeignKey(RulePacks, on_delete=models.CASCADE, db_column='rule_pack_id')
    question_pack = models.ForeignKey(QuestionPacks, on_delete=models.CASCADE, db_column='question_pack_id')
    
    class Meta:
        db_table = 'lobby_configs'
        verbose_name = 'Конфигурация лобби'
        verbose_name_plural = 'Конфигурации лобби'
    
    def __str__(self):
        return f"Config #{self.id}"


class Lobbys(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE, db_column='user_id')
    lobby_name = models.CharField(max_length=255)
    password = models.CharField(max_length=255, blank=True, default='')
    lobby_type = models.ForeignKey(LobbyTypes, on_delete=models.CASCADE, db_column='lobby_type_id')
    lobby_config = models.ForeignKey(LobbyConfigs, on_delete=models.CASCADE, db_column='lobby_config_id')
    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=255, default='waiting')
    
    class Meta:
        db_table = 'lobbys'
        verbose_name = 'Лобби'
        verbose_name_plural = 'Лобби'
    
    def __str__(self):
        return self.lobby_name or f"Лобби #{self.id}"


class Rules(models.Model):
    name = models.CharField(max_length=255)
    time_to_answer_sec = models.IntegerField()
    time_to_game_min = models.IntegerField()
    difficulty_max = models.DecimalField(max_digits=4, decimal_places=2)
    difficulty_min = models.DecimalField(max_digits=4, decimal_places=2)
    
    class Meta:
        db_table = 'rules'
        verbose_name = 'Правило'
        verbose_name_plural = 'Правила'
    
    def __str__(self):
        return self.name if self.name else f"Правило #{self.id}"


class RuleLists(models.Model):
    rule_pack = models.ForeignKey(RulePacks, on_delete=models.CASCADE, db_column='rule_pack_id')
    rule = models.ForeignKey(Rules, on_delete=models.CASCADE, db_column='rule_id')
    
    class Meta:
        db_table = 'rule_lists'
        verbose_name = 'Список правил'
        verbose_name_plural = 'Списки правил'
    
    def __str__(self):
        pack = self.rule_pack.name if self.rule_pack and self.rule_pack.name else f"Pack {self.rule_pack_id}"
        rule = self.rule.name if self.rule and self.rule.name else f"Rule {self.rule_id}"
        return f"{pack} - {rule}"


class Questions(models.Model):
    text = models.TextField()
    image = models.TextField()
    correct_answer = models.CharField(max_length=255)
    difficulty = models.DecimalField(max_digits=4, decimal_places=2)
    total_attempts = models.IntegerField()
    correct_attempts = models.IntegerField()
    correct_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    question_number = models.IntegerField()
    question_theme = models.TextField()
    
    class Meta:
        db_table = 'questions'
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'
    
    def __str__(self):
        if self.text:
            return self.text[:50] + "..." if len(self.text) > 50 else self.text
        return f"Вопрос #{self.id}"


class QuestionLists(models.Model):
    question_pack = models.ForeignKey(QuestionPacks, on_delete=models.CASCADE, db_column='question_pack_id')
    question = models.ForeignKey(Questions, on_delete=models.CASCADE, db_column='question_id')
    
    class Meta:
        db_table = 'question_lists'
        verbose_name = 'Список вопросов'
        verbose_name_plural = 'Списки вопросов'
    
    def __str__(self):
        pack = self.question_pack.name if self.question_pack and self.question_pack.name else f"Pack {self.question_pack_id}"
        question_text = self.question.text[:30] if self.question and self.question.text else f"Question {self.question_id}"
        return f"{pack} - {question_text}"


class Rankings(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE, db_column='user_id')
    score = models.DecimalField(max_digits=10, decimal_places=2)
    lobby_type = models.IntegerField()
    last_update = models.DateTimeField()
    
    class Meta:
        db_table = 'rankings'
        verbose_name = 'Рейтинг'
        verbose_name_plural = 'Рейтинги'
    
    def __str__(self):
        user_name = self.user.nickname if self.user and self.user.nickname else f"User {self.user_id}"
        return f"{user_name} - {self.score} очков"


class LobbyResults(models.Model):
    lobby = models.ForeignKey(Lobbys, on_delete=models.CASCADE, db_column='lobby_id')
    user = models.ForeignKey(Users, on_delete=models.CASCADE, db_column='user_id')
    finished_at = models.DateTimeField()
    user_place = models.IntegerField()
    user_score = models.DecimalField(max_digits=10, decimal_places=2)
    ranking = models.ForeignKey(Rankings, on_delete=models.CASCADE, db_column='ranking_id', null=True, blank=True)
    
    class Meta:
        db_table = 'lobby_results'
        verbose_name = 'Результат лобби'
        verbose_name_plural = 'Результаты лобби'
    
    def __str__(self):
        lobby_name = self.lobby.lobby_name if self.lobby and self.lobby.lobby_name else f"Lobby {self.lobby_id}"
        user_name = self.user.nickname if self.user and self.user.nickname else f"User {self.user_id}"
        return f"{lobby_name} - {user_name} - {self.user_place} место"


class UserStatistics(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE, db_column='user_id')
    daily_tournament_wins = models.IntegerField(default=0)
    weekly_tournament_wins = models.IntegerField(default=0)
    monthly_tournament_wins = models.IntegerField(default=0)
    yearly_tournament_wins = models.IntegerField(default=0)
    best_place_daily = models.IntegerField(default=0)
    best_place_weekly = models.IntegerField(default=0)
    best_place_monthly = models.IntegerField(default=0)
    best_place_yearly = models.IntegerField(default=0)
    fastest_time_seconds = models.IntegerField(default=0)
    total_tournaments_played = models.IntegerField(default=0)
    total_top100_finishes = models.IntegerField(default=0)
    allowed_tournament_level = models.IntegerField(default=1)
    
    class Meta:
        db_table = 'user_statistics'
        verbose_name = 'Статистика пользователя'
        verbose_name_plural = 'Статистика пользователей'
    
    def __str__(self):
        user_name = self.user.nickname if self.user and self.user.nickname else f"User {self.user_id}"
        return f"Статистика {user_name}"
