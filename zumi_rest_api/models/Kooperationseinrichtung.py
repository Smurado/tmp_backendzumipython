from django.db import models

from zumi_rest_api.models.Projekt import Projekt


class Kooperationseinrichtung(models.Model):
    name = models.CharField(max_length=255)
    webseite = models.CharField(max_length=255)
    telefonnummer = models.CharField(max_length=15) # maximale Länge von Rufnummern, CharField ermöglicht führende Nullen.
    email = models.EmailField()
    social_media = models.CharField(max_length=255)

    projekte = models.ManyToManyField(
        Projekt,
        through='ProjektKooperationseinrichtung',
        related_name='kooperationseinrichtugnen'
    )

    def __str__(self) -> str:
        return self.name