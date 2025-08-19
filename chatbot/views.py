# chatbot/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .utils.processing import DocumentProcessor  # Your processing class

processor = DocumentProcessor()

@method_decorator(csrf_exempt, name='dispatch')
class ChatBotView(APIView):
    def post(self, request):
        try:
            question = request.data.get('question', '').strip().lower()
            
            # Gestion des salutations
            if question in ['bonjour', 'salut', 'hello']:
                return Response({
                    "response": "Bonjour ! Comment puis-je vous aider sur le football africain aujourd'hui ?",
                    "sources": []
                })
            
            # Validation de la question
            if not question or not isinstance(question, str):
                return Response(
                    {"error": "Valid question string is required"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Process question through your DocumentProcessor
            result = processor.get_answer(question)
            
            # Return properly formatted response
            return Response({
                "response": result.get("response", "No answer generated"),
                "sources": result.get("sources", [])
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response(
                {
                    "error": "Failed to process question",
                    "details": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )