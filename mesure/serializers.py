from rest_framework import serializers
from .models import BodyMeasurement

class BodyMeasurementSerializer(serializers.ModelSerializer):
    class Meta:
        model = BodyMeasurement
        fields = '__all__'
        read_only_fields = ('shoulder_width', 'chest_width', 'waist_width', 
                          'arm_length', 'leg_length', 'created_at')
