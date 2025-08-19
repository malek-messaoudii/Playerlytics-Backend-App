from rest_framework import serializers
from .models import contact

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = contact
        fields = ['id', 'metier', 'nom', 'prenom', 'email', 'telephone', 'nomclub', 'message']
        extra_kwargs = {
            'metier': {'required': True},
            'nom': {'required': True},
            'prenom': {'required': True},
            'email': {'required': True},
            'telephone': {'required': True},
            'message': {'required': True},
            'nomclub': {'required': False}  # This is the only optional field
        }

    def validate_email(self, value):
        """
        Custom validation for email field
        """
        if not value:
            raise serializers.ValidationError("Email is required")
        return value

    def validate_telephone(self, value):
        """
        Custom validation for telephone field
        """
        if not value:
            raise serializers.ValidationError("Telephone is required")
        return value