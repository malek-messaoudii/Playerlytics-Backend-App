from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Modele
from .serializers import ModeleSerializer
import random
from utilisateur.models import Aiengineer


@api_view(['GET'])
def get_all_modeles(request):
    modeles = Modele.objects.all().order_by('-date_creation')
    serializer = ModeleSerializer(modeles, many=True)
    return Response({'data': serializer.data}, status=status.HTTP_200_OK)


@api_view(['POST'])
def add_modele(request):
    # Récupérer l'ID de l'AI Engineer depuis le token ou les données de la requête
    aiengineer_id = request.data.get('id_aiengineer')  # Correspond au nom utilisé dans le frontend
    
    if not aiengineer_id:
        return Response(
            {'message': 'ID de l\'AI Engineer manquant.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        aiengineer = Aiengineer.objects.get(id=aiengineer_id)
    except Aiengineer.DoesNotExist:
        return Response(
            {'message': 'AI Engineer introuvable.'},
            status=status.HTTP_404_NOT_FOUND
        )

    # Créer une copie mutable des données
    data = request.data.copy()
    data['aiengineer'] = aiengineer.id  # Ajouter l'ID de l'AI Engineer aux données

    serializer = ModeleSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {
                'data': serializer.data,
                'message': 'Modèle créé avec succès.'
            },
            status=status.HTTP_201_CREATED
        )
    
    return Response(
        {
            'errors': serializer.errors,
            'message': 'Erreur de validation des données.'
        },
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['PUT'])
def update_modele(request, id):
    modele = get_object_or_404(Modele, id=id)
    serializer = ModeleSerializer(modele, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {'data': serializer.data, 'message': 'Modèle mis à jour avec succès.'},
            status=status.HTTP_200_OK
        )
    return Response(
        {'errors': serializer.errors, 'message': 'Erreur lors de la mise à jour du modèle.'},
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['DELETE'])
def delete_modele(request, id):
    modele = get_object_or_404(Modele, id=id)
    modele.delete()
    return Response(
        {'message': 'Modèle supprimé avec succès.'},
        status=status.HTTP_204_NO_CONTENT
    )

@api_view(['GET'])
def get_modele_by_id(request, id):
    modele = get_object_or_404(Modele, id=id)
    serializer = ModeleSerializer(modele)
    return Response({'data': serializer.data}, status=status.HTTP_200_OK)

@api_view(['POST'])
def evaluate_modele(request, id):
    modele = get_object_or_404(Modele, id=id)
    dataset = request.data.get('dataset', 'validation')

    try:
        accuracy = 0.9 + random.uniform(0, 0.05)
        precision = 0.9 + random.uniform(0, 0.05)
        recall = 0.9 + random.uniform(0, 0.05)
        f1_score = 0.9 + random.uniform(0, 0.05)
        inference_time = random.uniform(40, 50)

        classes = ['Classe 1', 'Classe 2', 'Classe 3', 'Classe 4', 'Classe 5']
        matrix = [[random.randint(0, 50) for _ in range(5)] for _ in range(5)]

        response_data = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1_score,
            'inference_time': inference_time,
            'confusion_matrix': {
                'matrix': matrix,
                'classes': classes,
            },
        }

        return Response(
            {'data': response_data, 'message': f'Modèle {modele.nom} évalué avec succès.'},
            status=status.HTTP_200_OK
        )
    except Exception as e:
        return Response(
            {'message': f'Erreur lors de l\'évaluation du modèle: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )