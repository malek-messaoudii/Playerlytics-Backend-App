from django.db import models

class Player(models.Model):
    player_id = models.AutoField(primary_key=True)
    player_name = models.CharField(max_length=255)
    team_name = models.CharField(max_length=255)
    tournament_category = models.CharField(max_length=255)
    position = models.CharField(max_length=100)
    jersey_number = models.FloatField(null=True, blank=True)
    height = models.FloatField(null=True, blank=True)
    preferred_foot = models.CharField(max_length=20, choices=[('Right', 'Right'), ('Left', 'Left'), ('Both', 'Both')])
    country_name = models.CharField(max_length=100)
    market_value = models.DecimalField(max_digits=15, decimal_places=2)
    currency = models.CharField(max_length=10)
    date_of_birth = models.DateField()
    contract_until = models.DateField(null=True, blank=True)
    age = models.IntegerField()

    def __str__(self):
        return f"{self.player_name} ({self.team_name})"

 
    class Meta:
        db_table = 'players'