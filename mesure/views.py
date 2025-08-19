from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from .models import BodyMeasurement
from .serializers import BodyMeasurementSerializer
from .utils import BodyMeasurementEstimator
import os
from django.conf import settings

class MeasurementAPIView(APIView):
    parser_classes = (MultiPartParser, FormParser)
    
    def post(self, request, *args, **kwargs):
        serializer = BodyMeasurementSerializer(data=request.data)
        
        if serializer.is_valid():
            # Save the model first to get the image path
            measurement = serializer.save()
            
            try:
                # Get the absolute path to the image
                image_path = os.path.join(settings.MEDIA_ROOT, str(measurement.image))
                
                # Process the image and estimate measurements
                estimator = BodyMeasurementEstimator()
                estimator.process_image(image_path)
                measurements = estimator.estimate_measurements(measurement.height)
                
                # Update the measurement with the results
                measurement.shoulder_width = measurements['shoulder_width']
                measurement.chest_width = measurements['chest_width']
                measurement.waist_width = measurements['waist_width']
                measurement.arm_length = measurements['arm_length']
                measurement.leg_length = measurements['leg_length']
                measurement.save()
                
                return Response(BodyMeasurementSerializer(measurement).data, status=status.HTTP_201_CREATED)
            
            except Exception as e:
                measurement.delete()  # Delete the measurement if processing fails
                return Response(
                    {'error': str(e)},
                       status=status.HTTP_400_BAD_REQUEST
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
