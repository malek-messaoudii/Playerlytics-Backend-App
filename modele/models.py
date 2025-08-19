from django.db import models
from django.utils import timezone
from utilisateur.models import Aiengineer  

class Modele(models.Model):
    id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=255)
    lien_notebook = models.URLField(max_length=500, blank=True, null=True)
    date_creation = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    statut = models.CharField(
        max_length=50,
        choices=[
            ('En développement', 'En développement'),
            ('En test', 'En test'),
            ('En production', 'En production'),
            ('Archivé', 'Archivé')
        ],
        default='En développement'
    )
    
    aiengineer = models.ForeignKey(Aiengineer, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.nom

    class Meta:
        db_table = 'modeles'
        ordering = ['-date_creation']
