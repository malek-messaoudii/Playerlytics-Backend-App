from rest_framework import serializers
from .models import utilisateur, organisation, Admin, Aiengineer, Datascientest
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.hashers import make_password

class UtilisateurSerializer(serializers.ModelSerializer):
    class Meta:
        model = utilisateur
        fields = ['id', 'email', 'is_active', 'role', 'datecreation']
        read_only_fields = ['id', 'is_active', 'role', 'datecreation']

class UtilisateurCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    confirmpassword = serializers.CharField(write_only=True)
    
    class Meta:
        model = utilisateur
        fields = ['email', 'password', 'confirmpassword', 'is_active', 'role']
        extra_kwargs = {
            'password': {'write_only': True},
            'confirmpassword': {'write_only': True}
        }

    def validate(self, data):
        if data['password'] != data['confirmpassword']:
            raise serializers.ValidationError("Passwords don't match")
        return data

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        validated_data['confirmpassword'] = validated_data['password']
        return super().create(validated_data)

class OrganisationSerializer(serializers.ModelSerializer):
    class Meta:
        model = organisation
        fields = '__all__'

class OrganisationRegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True)
    confirmpassword = serializers.CharField(write_only=True)
    tokens = serializers.SerializerMethodField()

    class Meta:
        model = organisation
        fields = [
            'email', 'password', 'confirmpassword',
            'nomclub', 'localisation', 'nomresponsable',
            'telephone', 'idfederal', 'tokens'
        ]
        extra_kwargs = {
            'password': {'write_only': True},
            'confirmpassword': {'write_only': True}
        }

    def validate(self, data):
        if data['password'] != data['confirmpassword']:
            raise serializers.ValidationError("Passwords don't match")
        return data

    def create(self, validated_data):
        validated_data.pop('confirmpassword')
        
        org = organisation.objects.create(
            email=validated_data['email'],
            password=validated_data['password'],
            nomclub=validated_data['nomclub'],
            localisation=validated_data['localisation'],
            nomresponsable=validated_data['nomresponsable'],
            telephone=validated_data['telephone'],
            idfederal=validated_data['idfederal'],
        )
        return org

    def get_tokens(self, obj):
        refresh = RefreshToken.for_user(obj)
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }



class AdminSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='utilisateur.email')
    is_active = serializers.BooleanField(source='utilisateur.is_active')

    class Meta:
        model = Admin
        fields = ['id', 'email', 'is_active', 'profession']
        read_only_fields = ['id']

class AdminRegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True)
    confirmpassword = serializers.CharField(write_only=True)
    tokens = serializers.SerializerMethodField()

    class Meta:
        model = Admin
        fields = ['email', 'password', 'confirmpassword', 'profession', 'tokens']

    def get_tokens(self, obj):
        refresh = RefreshToken.for_user(obj.utilisateur)
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }

    def create(self, validated_data):
        email = validated_data.pop('email')
        password = validated_data.pop('password')
        validated_data.pop('confirmpassword')
        
        user = utilisateur.objects.create(
            email=email,
            password=make_password(password),
            confirmpassword=make_password(password),
            role='admin'
        )
        
        admin = Admin.objects.create(
            utilisateur_ptr=user,
            **validated_data
        )
        return admin

class OrganisationUpdateSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='utilisateur.email', required=False)

    class Meta:
        model = organisation
        fields = [
            'email',
            'nomclub',
            'nomresponsable',
            'localisation',
            'telephone',
            'idfederal'
        ]
        extra_kwargs = {
            'email': {'required': False},
            'telephone': {'required': False},
            'idfederal': {'required': False}
        }

    def update(self, instance, validated_data):
        # Mise à jour de l'email s'il est présent
        user_data = validated_data.pop('utilisateur', {})
        email = user_data.get('email', None)

        if email:
            if hasattr(instance, 'utilisateur'):
                instance.utilisateur.email = email
                instance.utilisateur.save()

        # Mise à jour des champs organisation
        return super().update(instance, validated_data)

class AiengineerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aiengineer
        fields = '__all__'
        extra_kwargs = {
            'password': {'write_only': True},
            'confirmpassword': {'write_only': True}
        }

class DatascientestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Datascientest
        fields = '__all__'
        extra_kwargs = {
            'password': {'write_only': True},
            'confirmpassword': {'write_only': True}
        }