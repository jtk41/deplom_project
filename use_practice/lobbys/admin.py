from django.contrib import admin
from .models import Roles, Users, Achievements, UserAchievements, LobbyTypes, RulePacks, QuestionPacks, LobbyConfigs, Lobbys, Rules, RuleLists, Questions, QuestionLists, Rankings, LobbyResults, UserStatistics

# Register your models here.

@admin.register(Questions)
class QuestionsAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'question_number', 'difficulty', 'correct_percentage')
    search_fields = ('text', 'question_number')
    list_filter = ('difficulty', 'question_number')

@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ('id', 'nickname', 'email', 'role')
    search_fields = ('nickname', 'email')
    list_filter = ('role',)

@admin.register(Rules)
class RulesAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'time_to_answer_sec', 'time_to_game_min', 'difficulty_min', 'difficulty_max')

@admin.register(Lobbys)
class LobbysAdmin(admin.ModelAdmin):
    list_display = ('id', 'lobby_name', 'user', 'lobby_type', 'status', 'created_at')
    list_filter = ('status', 'lobby_type')

@admin.register(LobbyResults)
class LobbyResultsAdmin(admin.ModelAdmin):
    list_display = ('id', 'lobby', 'user', 'user_place', 'user_score', 'finished_at')
    list_filter = ('user_place',)

@admin.register(Achievements)
class AchievementsAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'requirement')

@admin.register(Rankings)
class RankingsAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'score', 'lobby_type', 'last_update')

@admin.register(Roles)
class RolesAdmin(admin.ModelAdmin):
    list_display = ('id', 'role_name')
    search_fields = ('role_name',)

@admin.register(UserAchievements)
class UserAchievementsAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'achievement', 'date_earned')
    search_fields = ('user__nickname', 'achievement__name')
    list_filter = ('date_earned',)

@admin.register(LobbyTypes)
class LobbyTypesAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')
    search_fields = ('name',)

@admin.register(RulePacks)
class RulePacksAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(QuestionPacks)
class QuestionPacksAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(LobbyConfigs)
class LobbyConfigsAdmin(admin.ModelAdmin):
    list_display = ('id', 'rule_pack', 'question_pack')
    search_fields = ('rule_pack__name', 'question_pack__name')

@admin.register(RuleLists)
class RuleListsAdmin(admin.ModelAdmin):
    list_display = ('id', 'rule_pack', 'rule')
    search_fields = ('rule_pack__name', 'rule__name')

@admin.register(QuestionLists)
class QuestionListsAdmin(admin.ModelAdmin):
    list_display = ('id', 'question_pack', 'question')
    search_fields = ('question_pack__name', 'question__text')

@admin.register(UserStatistics)
class UserStatisticsAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_tournaments_played', 'daily_tournament_wins', 
                    'weekly_tournament_wins', 'monthly_tournament_wins', 'yearly_tournament_wins')
    search_fields = ('user__nickname',)