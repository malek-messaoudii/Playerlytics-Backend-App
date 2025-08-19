from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import PlayerSerializer
from .models import Player

@api_view(['GET'])
def get_players_by_team(request, team_name):
    try:
        players = Player.objects.filter(team_name__iexact=team_name)
        serializer = PlayerSerializer(players, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
def add_player(request):
    serializer = PlayerSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Player added successfully', 'player': serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_all_players(request):
    players = Player.objects.all()
    serializer = PlayerSerializer(players, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
def get_all_teams(request):
    try:
        teams = Player.objects.values_list('team_name', flat=True).distinct()
        return Response({'teams': list(teams)}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['GET'])
def get_player_ids_by_team(request, team_name):
    try:
        player_ids = Player.objects.filter(team_name__iexact=team_name).values_list('player_id', flat=True)
        return Response({'player_ids': list(player_ids)}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['PUT'])
def update_player(request, player_id):
    player = get_object_or_404(Player, player_id=player_id)
    serializer = PlayerSerializer(player, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Player updated successfully', 'player': serializer.data}, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_player(request, player_id):
    player = get_object_or_404(Player, player_id=player_id)
    player.delete()
    return Response({'message': 'Player deleted successfully'}, status=status.HTTP_204_NO_CONTENT)

