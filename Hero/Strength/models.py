from django.db import models

# Create your models here.

class StrengthСharacter(models.Model):
    name = models.CharField(max_length=50)
    health = models.IntegerField(max_length=150)
    mana = models.IntegerField(max_length=150)
    agility = models.IntegerField(max_length=150)


class СharacterClass(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)











