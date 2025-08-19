from django.db import models

class contact(models.Model):
    metier = models.CharField(max_length=255)
    nom = models.CharField(max_length=255)
    prenom = models.CharField(max_length=255)
    email = models.EmailField()
    telephone = models.CharField(max_length=20)
    nomclub = models.CharField(max_length=255, blank=True, null=True)  
    message = models.TextField()
    
    class Meta:
        db_table = 'Contact'
        verbose_name = 'Contact'
        verbose_name_plural = 'Contacts'

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.email})"