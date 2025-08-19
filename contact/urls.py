from django.urls import path
from .views import create_contact

urlpatterns = [
    path('addcontact/', create_contact, name='create_contact'),
]