from django.db import models

from zumi_rest_api.models.Projekt import Projekt

class SustainableDevelopmentGoal(models.Model):
    nummer = models.IntegerField()
    name = models.CharField(max_length=255)

    projekte = models.ManyToManyField(
        Projekt,
        through='ProjektSDG',
        related_name="sdgs"
    )

    def __str__(self) -> str:
        return f"SDG {self.nummer}: {self.name}"