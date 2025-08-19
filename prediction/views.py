# from django.shortcuts import render
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status
# from .models import Prediction
# from django.core.exceptions import ObjectDoesNotExist
# from utilisateur.models import organisation
# from django.db import connections
# from django.http import HttpResponse
# import joblib
# import numpy as np
# from .serializers import PlayerPredictionSerializer
# from django.conf import settings
# import os

# # Corrected path - ensure this matches your actual directory structure
# model_path = os.path.join(settings.BASE_DIR, 'prediction', 'model', 'player_price_predictor.pkl')

# # Debugging
# print(f"Looking for model at: {model_path}")
# print(f"Path exists: {os.path.exists(model_path)}")

# try:
#     model = joblib.load(model_path)
#     print("Model loaded successfully")
# except Exception as e:
#     print(f"Model loading failed. Current working directory: {os.getcwd()}")
#     print(f"Directory contents: {os.listdir(os.path.dirname(model_path))}")
#     raise Exception(f"Failed to load model: {str(e)}")


# # @api_view(['GET'])
# # def count_predictions(request):
# #     try:
# #         total = Prediction.objects.count()
# #         return Response({'total_predictions': total}, status=status.HTTP_200_OK)
# #     except Exception as e:
# #         return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# # @api_view(['POST'])
# # def add_prediction(request):
# #     try:
# #         # Get data with defaults
# #         player_name = request.data.get('player_name', 'Unknown')
# #         predicted_price = request.data.get('predicted_price')
# #         organisation_id = request.data.get('organisation_id')
# #         additional_info = request.data.get('additional_info', {})

# #         # Validate required fields
# #         if predicted_price is None:
# #             return Response({
# #                 'error': 'predicted_price is required'
# #             }, status=status.HTTP_400_BAD_REQUEST)

# #         # Handle organisation
# #         org = None
# #         if organisation_id:
# #             try:
# #                 org = organisation.objects.get(id=organisation_id)
# #             except organisation.DoesNotExist:
# #                 return Response({
# #                     'error': f'Organisation with ID {organisation_id} not found'
# #                 }, status=status.HTTP_404_NOT_FOUND)

# #         # Create prediction
# #         prediction = Prediction.objects.create(
# #             player_name=player_name,
# #             predicted_price=predicted_price,
# #             organisation=org,
# #             additional_info=additional_info
# #         )

# #         # Serialize response
# #         serializer = PlayerPredictionSerializer(prediction)
# #         return Response(serializer.data, status=status.HTTP_201_CREATED)
        
# #     except Exception as e:
# #         return Response({
# #             'error': f'Server error: {str(e)}'
# #         }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# # @api_view(['GET'])
# # def get_predictions_by_organisation(request, organisation_id):
# #     try:
# #         predictions = Prediction.objects.filter(organisation__id=organisation_id)
# #         if not predictions.exists():
# #             return Response(
# #                 {'message': 'No predictions found for this organisation'},
# #                 status=status.HTTP_404_NOT_FOUND
# #             )

# #         serializer = PlayerPredictionSerializer(predictions, many=True)
# #         return Response(serializer.data, status=status.HTTP_200_OK)
# #     except Exception as e:
# #         return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# # @api_view(['POST'])
# # def predict_player_price(request):
# #     try:
# #         data = request.data
        
# #         # List of all required features
# #         required_features = [
# #             'Age', 'Nationality', 'Club', 'Wage', 'Position',
# #             'Crossing', 'Finishing', 'HeadingAccuracy', 'ShortPassing',
# #             'Volleys', 'Dribbling', 'Curve', 'FKAccuracy', 'LongPassing',
# #             'BallControl', 'Acceleration', 'SprintSpeed', 'Agility',
# #             'Reactions', 'Balance', 'ShotPower', 'Jumping', 'Stamina',
# #             'Strength', 'LongShots', 'Aggression', 'Interceptions',
# #             'Positioning', 'Vision', 'Penalties', 'Composure', 'Marking',
# #             'StandingTackle', 'SlidingTackle', 'GKDiving', 'GKHandling',
# #             'GKKicking', 'GKPositioning', 'GKReflexes'
# #         ]
        
# #         # Validate all features are present
# #         missing_features = [f for f in required_features if f not in data]
# #         if missing_features:
# #             return Response({
# #                 'error': f'Missing features: {missing_features}'
# #             }, status=status.HTTP_400_BAD_REQUEST)

# #         # Prepare features array
# #         features = [data[f] for f in required_features]
# #         features = np.array(features).reshape(1, -1)
        
# #         # Make prediction
# #         predicted_price = model.predict(features)[0]

# #         # Create prediction record
# #         prediction = Prediction.objects.create(
# #             player_name=data.get('PlayerName', 'Unknown'),
# #             predicted_price=predicted_price,
# #             additional_info=data  # Store all input data as additional info
# #         )

# #         # Return response
# #         serializer = PlayerPredictionSerializer(prediction)
# #         return Response({
# #             'prediction': serializer.data,
# #             'predicted_price': predicted_price
# #         }, status=status.HTTP_201_CREATED)

# #     except Exception as e:
# #         return Response({
# #             'error': f'Prediction failed: {str(e)}'
# #         }, status=status.HTTP_400_BAD_REQUEST)