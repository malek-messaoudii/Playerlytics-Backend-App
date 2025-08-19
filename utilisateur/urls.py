from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_organisation, name='register_org'),
    path('login/', views.login, name='login'),
    path('getrole/', views.get_role_by_email, name='get_role_by_email'),
    path('getid/', views.get_id_by_email, name='get_id_by_email'),
    path('getnomclub/', views.get_nomclub_by_email, name='get_nomclub_by_email'),
    path('getbyemail/<str:email>/', views.get_user_by_email, name='get_user_by_email'),
    path('users/', views.get_all_organisations, name='get_all_users'),
    path('updateuser/<str:email>/', views.update_user, name='update_user'),
    path('delete/<str:id>', views.delete_user, name='delete_user'),
    path('changepasswordbyemail/<str:email>/', views.change_password_by_email, name='change_password_by_email'),
    path('addadmin/', views.create_admin, name='create_admin'),
    path('countorganisations/', views.count_organisations, name='count_organisations'),
    path('orgactive/', views.organisations_activity, name='organisation_actives'),
    path('getalladmins/', views.get_all_admins, name='get_all_admins'),
    path('addsousadmin/', views.add_sous_admin, name='add_sous_admin'),
    path('dashboard/', views.update_organisation_dashboard, name='update_organisation_dashboard'),
    path('getdashboard/', views.get_organisation_dashboard, name='get_organisation_dashboard'),

]

