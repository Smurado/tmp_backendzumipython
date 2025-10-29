from django.db import models
from zumi_rest_api.models.Projektstatus import Projektstatus

class Projekt(models.Model):
    name = models.CharField(max_length=50)
    beschreibung = models.TextField()
    titelbild = models.FilePathField(blank=True)  # Hier sollte der Pfad zum Titelbild gespeichert werden /blank=True bis default Bild gesetzt ist.
    bild = models.FilePathField(blank=True)
    erklaerbild = models.FilePathField(blank=True)
    plz = models.CharField(max_length=5)  # Einheitliche PLZ-Länge, angepasst an deutsche Postleitzahlen
    land = models.CharField(max_length=255)
    ort = models.CharField(max_length=255)
    vorbereitungszeit = models.CharField(max_length=255)
    umsetzungszeit = models.CharField(max_length=255)
    beginn = models.DateField()
    ende = models.DateField()

    projektstatus = models.ForeignKey(
        Projektstatus,
        on_delete=models.CASCADE,
        related_name="projekte"
    )

    def __str__(self) -> str:
        return f"{self.name} ({self.plz})"