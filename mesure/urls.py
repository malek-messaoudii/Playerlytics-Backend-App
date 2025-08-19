from django.urls import path
from .views import MeasurementAPIView

urlpatterns = [
    path('measure/', MeasurementAPIView.as_view(), name='measure-body'),
]

