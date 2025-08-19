from django.db import models
from utilisateur.models import organisation

class Prediction(models.Model):
    player_name = models.CharField(max_length=255)
    predicted_price = models.FloatField()
    prediction_date = models.DateTimeField(auto_now_add=True)
    additional_info = models.JSONField(null=True, blank=True)
    organisation = models.ForeignKey(
        organisation, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True
    )

    def __str__(self):
        return f"{self.player_name} - {self.predicted_price}"

    class Meta:
        db_table = 'Prediction'
        ordering = ['-prediction_date']