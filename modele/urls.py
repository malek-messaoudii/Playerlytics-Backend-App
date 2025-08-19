from django.urls import path
from . import views

urlpatterns = [
    path('all/', views.get_all_modeles, name='get_all_modeles'),
    path('add/', views.add_modele, name='add_modele'),
    path('get/<int:id>/', views.get_modele_by_id, name='get_modele_by_id'),
    path('update/<int:id>/', views.update_modele, name='update_modele'),
    path('delete/<int:id>/', views.delete_modele, name='delete_modele'),
    path('evaluate/<int:id>/', views.evaluate_modele, name='evaluate_modele'),

]
