from django.db import models

class Rolle(models.Model):

    beschreibung = models.CharField(max_length=255, unique=True)

    def __str__(self) -> str:
        return self.beschreibung