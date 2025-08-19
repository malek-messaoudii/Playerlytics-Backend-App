from django.urls import path
from . import views

urlpatterns = [
    path('getallplayers/', views.get_all_players, name='get_all_players'),
    path('addplayer/', views.add_player, name='add_player'),
    path('getnameteam/', views.get_all_teams, name='getnameteam'),
    path('team/<str:team_name>/', views.get_players_by_team, name='get_players_by_team'),
    path('update/<int:player_id>/', views.update_player, name='update_player'),
    path('delete/<int:player_id>/', views.delete_player, name='delete_player'),
    path('ids/<str:team_name>/', views.get_player_ids_by_team),

]
