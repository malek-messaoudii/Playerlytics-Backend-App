# serializers.py
from rest_framework import serializers
from .models import Prediction

class PlayerPredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prediction
        fields = ['id', 'player_name', 'predicted_price', 'prediction_date', 'additional_info']
