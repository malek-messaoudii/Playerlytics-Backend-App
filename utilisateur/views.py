from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.hashers import check_password, make_password
from .serializers import (
    OrganisationRegisterSerializer,
    OrganisationUpdateSerializer,
    OrganisationSerializer,
    AiengineerSerializer,
    DatascientestSerializer
)
from .models import organisation, utilisateur, Admin, Aiengineer, Datascientest
from django.core.exceptions import ObjectDoesNotExist
from django.utils import timezone
from django.db.models import Prefetch


@api_view(['PUT'])
def change_password_by_email(request, email):
    try:
        current_password = request.data.get('current_password')
        new_password = request.data.get('new_password')
        confirm_password = request.data.get('confirm_password')

        if not all([current_password, new_password, confirm_password]):
            return Response(
                {"error": "All fields are required"}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        if new_password != confirm_password:
            return Response(
                {"error": "New passwords don't match"}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # Get the base user
            user = utilisateur.objects.get(email=email)
            
            # Check current password
            if not check_password(current_password, user.password):
                return Response(
                    {"error": "Current password is incorrect"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Update password
            user.password = make_password(new_password)
            user.confirmpassword = user.password
            user.save()

            return Response(
                {"success": "Password updated successfully"}, 
                status=status.HTTP_200_OK
            )

        except utilisateur.DoesNotExist:
            return Response(
                {"error": f"User with email {email} not found"},
                status=status.HTTP_404_NOT_FOUND
            )

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['POST'])
def register_organisation(request):
    if request.method == 'POST':
        serializer = OrganisationRegisterSerializer(data=request.data)
        
        if serializer.is_valid():
            org = serializer.save()
            
            return Response({
                'organisation': {
                    'id': org.id,
                    'nomclub': org.nomclub,
                    'email': org.email,
                    'nomresponsable': org.nomresponsable
                },
                'tokens': serializer.get_tokens(org),
                'message': 'Organisation registered successfully'
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['POST'])
def login(request):
    if request.method == 'POST':
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response(
                {'error': 'Email and password are required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user = utilisateur.objects.get(email=email)
            
            if not check_password(password, user.password):
                return Response(
                    {'error': 'Invalid credentials'},
                    status=status.HTTP_401_UNAUTHORIZED
                )

            # Base user data
            user_data = {
                'id': user.id,
                'email': user.email,
                'role': user.role,
                'is_active': user.is_active,
                'datecreation': user.datecreation.strftime("%Y-%m-%d %H:%M:%S")
            }

            # Add role-specific data
            if user.role == 'admin' and hasattr(user, 'admin'):
                user_data.update({
                    'profession': user.admin.profession
                })
            elif user.role == 'organisation' and hasattr(user, 'organisation'):
                org = user.organisation
                user_data.update({
                    'nomclub': org.nomclub,
                    'localisation': org.localisation,
                    'nomresponsable': org.nomresponsable,
                    'telephone': org.telephone,
                    'idfederal': org.idfederal
                })
            elif user.role == 'aiengineer' and hasattr(user, 'aiengineer'):
                user_data.update({
                    'profession': user.aiengineer.profession
                })
            elif user.role == 'datascientest' and hasattr(user, 'datascientest'):
                user_data.update({
                    'profession': user.datascientest.profession
                })

            # Generate tokens
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'user': user_data,
                'tokens': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                },
                'message': 'Login successful'
            }, status=status.HTTP_200_OK)

        except utilisateur.DoesNotExist:
            return Response(
                {'error': 'Invalid credentials'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

@api_view(['POST'])
def get_role_by_email(request):
    email = request.data.get('email')
    
    if not email:
        return Response(
            {'error': 'Email is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        user = utilisateur.objects.get(email=email)
        return Response({
            'role': user.role,
            'message': 'Role found'
        }, status=status.HTTP_200_OK)
        
    except utilisateur.DoesNotExist:
        return Response(
            {'error': 'User not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
@api_view(['GET'])
def get_organisation_dashboard(request):
    """
    Récupère le lien du dashboard d'une organisation par son nom
    """
    nomclub = request.query_params.get('nomclub')
    
    if not nomclub:
        return Response(
            {'error': 'Le paramètre nomclub est requis'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        # Récupérer l'organisation par nomclub (insensible à la casse)
        org = organisation.objects.get(nomclub__iexact=nomclub)
        
        return Response({
            'organisation': {
                'id': org.id,
                'nomclub': org.nomclub,
                'liendash': org.liendash if org.liendash else None
            },
            'message': 'Lien du dashboard récupéré avec succès'
        }, status=status.HTTP_200_OK)

    except organisation.DoesNotExist:
        return Response(
            {'error': f'Organisation avec le nom "{nomclub}" non trouvée'},
            status=status.HTTP_404_NOT_FOUND
        )
    except organisation.MultipleObjectsReturned:
        return Response(
            {'error': f'Plusieurs organisations trouvées avec le nom "{nomclub}"'},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
    
@api_view(['PUT'])
def update_organisation_dashboard(request):
    """
    Permet à un data scientist de mettre à jour le lien du dashboard d'une organisation par nomclub
    """
    # Récupérer le nom du club et le nouveau lien depuis la requête
    nomclub = request.data.get('nomclub')
    new_link = request.data.get('liendash')
    
    if not nomclub:
        return Response(
            {'error': 'Le nom du club est requis'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    if not new_link:
        return Response(
            {'error': 'Le lien du dashboard est requis'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        # Récupérer l'organisation par nomclub (case insensitive)
        org = organisation.objects.get(nomclub__iexact=nomclub)
        
        # Mettre à jour le lien
        org.liendash = new_link
        org.save()

        return Response({
            'message': 'Lien du dashboard mis à jour avec succès',
            'organisation': {
                'id': org.id,
                'nomclub': org.nomclub,
                'liendash': org.liendash
            }
        }, status=status.HTTP_200_OK)

    except organisation.DoesNotExist:
        return Response(
            {'error': f'Organisation avec le nom "{nomclub}" non trouvée'},
            status=status.HTTP_404_NOT_FOUND
        )
    except organisation.MultipleObjectsReturned:
        return Response(
            {'error': f'Plusieurs organisations trouvées avec le nom "{nomclub}"'},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['POST'])
def get_id_by_email(request):
    email = request.data.get('email')
    
    if not email:
        return Response(
            {'error': 'Email is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        user = utilisateur.objects.get(email=email)
        return Response({
            'id': user.id,
            'message': 'Id found'
        }, status=status.HTTP_200_OK)
        
    except utilisateur.DoesNotExist:
        return Response(
            {'error': 'User not found'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['POST'])
def get_nomclub_by_email(request):
    email = request.data.get('email')
    
    if not email:
        return Response(
            {'error': 'Email is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        user = utilisateur.objects.get(email=email)
        
        if hasattr(user, 'organisation'):
            return Response({
                'nomclub': user.organisation.nomclub,
                'message': 'Club Name found'
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'error': 'No organisation associated with this user'
            }, status=status.HTTP_404_NOT_FOUND)

    except utilisateur.DoesNotExist:
        return Response(
            {'error': 'User not found'},
            status=status.HTTP_404_NOT_FOUND
        )
@api_view(['GET'])
def get_user_by_email(request, email):
    try:
        user = utilisateur.objects.get(email=email)
        
        response_data = {
            'id': user.id,
            'email': user.email,
            'role': user.role,
            'is_active': user.is_active,
            'datecreation': user.datecreation.strftime("%Y-%m-%d %H:%M:%S")
        }

        if user.role == 'organisation':
            try:
                org = user.organisation
                response_data.update({
                    'nomclub': org.nomclub,
                    'localisation': org.localisation,
                    'nomresponsable': org.nomresponsable,
                    'telephone': org.telephone,
                    'idfederal': org.idfederal
                })
            except organisation.DoesNotExist:
                pass

        elif user.role == 'Aiengineer':
            try:
                ai_engineer = user.aiengineer
                response_data.update({
                    'profession': ai_engineer.profession
                })
            except Aiengineer.DoesNotExist:
                pass

        elif user.role == 'Datascientest':
            try:
                data_scientist = user.datascientest
                response_data.update({
                    'profession': data_scientist.profession
                })
            except Datascientest.DoesNotExist:
                pass
        
        return Response(response_data, status=status.HTTP_200_OK)
    
    except utilisateur.DoesNotExist:
        return Response(
            {'error': 'User not found'},
            status=status.HTTP_404_NOT_FOUND
        )
@api_view(['GET'])
def organisations_activity(request):
    active_count = organisation.objects.filter(is_active=True).count()
    inactive_count = organisation.objects.filter(is_active=False).count()
    
    return Response({
        'active_count': active_count,
        'inactive_count': inactive_count
    })
@api_view(['GET'])
def get_all_organisations(request):
    try:
        organisations = organisation.objects.all()
        serializer = OrganisationSerializer(organisations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response(
            {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
@api_view(['GET'])
def get_all_admins(request):
    try:
        aiengineers = Aiengineer.objects.all()
        datascientists = Datascientest.objects.all()
        
        aiengineer_serializer = AiengineerSerializer(aiengineers, many=True)
        datascientist_serializer = DatascientestSerializer(datascientists, many=True)
        
        response_data = {
            'aiengineers': aiengineer_serializer.data,
            'datascientists': datascientist_serializer.data
        }
        
        return Response(response_data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response(
            {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
@api_view(['POST'])
def add_sous_admin(request):
    data = request.data
    email = data.get('email')
    password = data.get('password')
    role = data.get('role')  # 'Aiengineer' ou 'Datascientest'
    profession = data.get('profession')

    if not email or not password or not role or not profession:
        return Response({'error': 'Tous les champs sont obligatoires'}, status=status.HTTP_400_BAD_REQUEST)
    
    if utilisateur.objects.filter(email=email).exists():
        return Response({'error': 'Email déjà existant'}, status=status.HTTP_400_BAD_REQUEST)

    if role == 'Aiengineer':
        sous_admin = Aiengineer(email=email, password=password, profession=profession)
    elif role == 'Datascientest':
        sous_admin = Datascientest(email=email, password=password, profession=profession)
    else:
        return Response({'error': 'Role invalide'}, status=status.HTTP_400_BAD_REQUEST)

    sous_admin.save()

    return Response({'message': 'Sous Admin ajouté avec succès'}, status=status.HTTP_201_CREATED)
    
@api_view(['PUT'])
def update_user(request, email):
    try:
        user = utilisateur.objects.get(email=email)
        
        # Mise à jour du mot de passe si fourni (commun à tous les rôles)
        if 'password' in request.data:
            user.password = make_password(request.data['password'])
            user.confirmpassword = user.password
            user.save()

        if user.role == 'organisation':
            org = user.organisation
            serializer = OrganisationUpdateSerializer(org, data=request.data, partial=True)
            
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Organisation mise à jour avec succès',
                    'user': serializer.data
                }, status=status.HTTP_200_OK)
            
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        elif user.role in ['Aiengineer', 'Datascientest']:
            # Pour Aiengineer/Datascientest, on ne permet de mettre à jour que la profession
            if 'profession' not in request.data:
                return Response(
                    {'error': 'Le champ profession est requis pour ce rôle'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if user.role == 'Aiengineer':
                professional = user.aiengineer
            else:  # Datascientest
                professional = user.datascientest
                
            professional.profession = request.data['profession']
            professional.save()
            
            return Response({
                'message': 'Profession mise à jour avec succès',
                'email': user.email,
                'profession': professional.profession
            }, status=status.HTTP_200_OK)

        else:
            return Response(
                {'error': 'Rôle non pris en charge pour la mise à jour'},
                status=status.HTTP_400_BAD_REQUEST
            )

    except utilisateur.DoesNotExist:
        return Response({'error': 'Utilisateur introuvable'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['DELETE'])
def delete_user(request, id):
    try:
        user = utilisateur.objects.get(pk=id)
        user.delete()
        return Response(
            {'message': 'User deleted successfully'},
            status=status.HTTP_200_OK  
        )
    except utilisateur.DoesNotExist:
        return Response(
            {'error': 'User not found'},
            status=status.HTTP_404_NOT_FOUND
        )

@api_view(['POST'])
def create_admin(request):
    if request.method == 'POST':
        try:
            email = request.data.get('email')
            password = request.data.get('password')
            profession = request.data.get('profession', 'Administrateur')

            if not email or not password:
                return Response(
                    {'error': 'Email and password are required'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if utilisateur.objects.filter(email=email).exists():
                return Response(
                    {'error': 'Email already exists'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Create admin directly
            admin = Admin.objects.create(
                email=email,
                password=password,
                confirmpassword=password,
                profession=profession
            )

            return Response(
                {
                    'message': 'Admin created successfully',
                    'admin_id': admin.id,
                    'email': admin.email,
                    'profession': admin.profession,
                    'date_created': admin.datecreation.strftime("%Y-%m-%d %H:%M:%S")
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    return Response(
        {'error': 'Method not allowed'},
        status=status.HTTP_405_METHOD_NOT_ALLOWED
    )


@api_view(['GET'])
def count_organisations(request):
    try:
        total = organisation.objects.count()
        
        return Response({
            'total_organisations': total
        }, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)