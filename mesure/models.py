from django.db import models
from django.core.validators import MinValueValidator

class BodyMeasurement(models.Model):
    image = models.ImageField(upload_to='measurement_images/')
    height = models.FloatField(validators=[MinValueValidator(0.1)])
    shoulder_width = models.FloatField(null=True, blank=True)
    chest_width = models.FloatField(null=True, blank=True)
    waist_width = models.FloatField(null=True, blank=True)
    arm_length = models.FloatField(null=True, blank=True)
    leg_length = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Measurement {self.id}"
