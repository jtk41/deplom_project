from django.urls import path
from . import views

app_name = 'lobbys'

urlpatterns = [
    path('', views.index_view, name='index'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('lobby/<int:lobby_id>/', views.lobby_detail_view, name='lobby_detail'),
    path('lobby/join/<int:lobby_id>/', views.join_lobby_view, name='join_lobby'),
    path('lobby/leave/<int:lobby_id>/', views.leave_lobby_view, name='leave_lobby'),
    path('lobby/create/', views.create_lobby_view, name='create_lobby'),
    path('lobby/start/<int:lobby_id>/', views.start_lobby_view, name='start_lobby'),
    path('lobby/finish/<int:lobby_id>/', views.finish_lobby_view, name='finish_lobby'),
    path('lobby/cancel/<int:lobby_id>/', views.cancel_lobby_view, name='cancel_lobby'),
    path('tournament/join/<int:tournament_id>/', views.join_tournament_view, name='join_tournament'),
    path('tournament/play/<int:lobby_id>/', views.play_tournament_view, name='play_tournament'),
    path('user-lobbies/', views.user_lobbies_view, name='user_lobbies'),
    path('tournament/play/<int:lobby_id>/', views.play_tournament_view, name='play_tournament'),
    path('user-lobbies/', views.user_lobbies_view, name='user_lobbies'),
    path('profile/', views.profile_view, name='profile'),
]