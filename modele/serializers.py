from rest_framework import serializers
from .models import Modele

class ModeleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Modele
        fields = ['id', 'nom', 'lien_notebook', 'date_creation', 'statut', 'aiengineer']  # <- added 'aiengineer'
        extra_kwargs = {
            'aiengineer': {'required': False}  # So it won't complain if not sent
        }
