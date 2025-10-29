from django.db import models
from zumi_rest_api.models.Kooperationseinrichtung import Kooperationseinrichtung
from zumi_rest_api.models.Projekt import Projekt

class ProjektKooperationseinrichtung(models.Model):
    projekt = models.ForeignKey(
        Projekt,
        on_delete=models.CASCADE,
        related_name="projekt_kooperationseinrichtung_entries"
    )
    kooperationseinrichtung = models.ForeignKey(
        Kooperationseinrichtung,
        on_delete=models.CASCADE,
        related_name="projekt_kooperationseinrichtung_entries"
    )
    class Meta:
        unique_together = [['kooperationseinrichtung', 'projekt']]

    def __str__(self) -> str:
        return f"{self.projekt.name} - {self.kooperationseinrichtung.name}"