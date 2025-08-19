from django.db import models
from django.contrib.auth.hashers import make_password
from django.utils import timezone

class utilisateur(models.Model):
    id = models.AutoField(primary_key=True)
    password = models.CharField(max_length=255)
    confirmpassword = models.CharField(max_length=255)
    email = models.EmailField(unique=True, null=True, blank=True)    
    is_active = models.BooleanField(default=True)
    role = models.CharField(max_length=255, default='organisation')
    datecreation = models.DateTimeField(default=timezone.now)
    
    class Meta:
        db_table = 'Utilisateur'

    def save(self, *args, **kwargs):
        # Auto-hash passwords on save if not already hashed
        if not self.password.startswith('pbkdf2_sha256$'):
            self.password = make_password(self.password)
            self.confirmpassword = self.password
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email

class Admin(utilisateur):
    profession = models.CharField(max_length=255, default='Administrateur')  # Fixed spelling
    
    class Meta:
        db_table = 'Admin'

    def save(self, *args, **kwargs):
        self.role = 'admin'  # Force role to admin
        super().save(*args, **kwargs)

class organisation(utilisateur):  
    nomclub = models.CharField(max_length=255) 
    localisation = models.CharField(max_length=255)
    nomresponsable = models.CharField(max_length=255)  
    telephone = models.CharField(max_length=20, unique=True)
    idfederal = models.CharField(max_length=255)
    liendash = models.URLField(max_length=500, blank=True, null=True, verbose_name="Lien du dashboard")
    
    class Meta:
        db_table = 'Organisation'
        verbose_name = 'Organisation'  # Added for better admin display
        verbose_name_plural = 'Organisations'

    def __str__(self):
        return f"{self.nomclub} ({self.idfederal})"  # More informative string representation

class Aiengineer(utilisateur):
    profession = models.CharField(max_length=255, default='Ingénieur en IA')  # Fixed spelling
    
    class Meta:
        db_table = 'Aiengineer'
        verbose_name = 'AI Engineer'
        verbose_name_plural = 'AI Engineers'

    def save(self, *args, **kwargs):
        self.role = 'Aiengineer'  
        super().save(*args, **kwargs)

class Datascientest(utilisateur):
    profession = models.CharField(max_length=255, default='Analyse de données')  # Fixed spelling
    
    class Meta:
        db_table = 'Datascientest'
        verbose_name = 'Data Scientist'
        verbose_name_plural = 'Data Scientists'

    def save(self, *args, **kwargs):
        self.role = 'Datascientest'  
        super().save(*args, **kwargs)