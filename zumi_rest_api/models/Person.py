from django.db import models
from django.contrib.auth.models import AbstractUser

from zumi_rest_api.models.Projekt import Projekt
from zumi_rest_api.models.Altersgruppe import Altersgruppe

class Person(AbstractUser):
    username = None # wir wollen den username nicht verwenden, da wir die email als username verwenden.
    email = models.EmailField(unique=True)  # E-Mail-Adresse als eindeutigen Benutzernamen verwenden
    plz = models.CharField(max_length=5) # maximale Länge von PLZ, CharField ermöglicht führende Nullen.
    land = models.CharField(max_length=50, blank=True)
    ort = models.CharField(max_length=255, blank=True)
    sprache = models.CharField(max_length=255) # Sollte in der Regel nur wenige Zeichen brauchen. Ich möchte aber keine Grenzfälle ausschließen.
    interessen = models.TextField(blank=True) # TextField, da es eine Liste von Interessen sein kann.
    staerken = models.TextField(blank=True)
     # blank true in avatar entfernen, sobald, default avatar gesetzt ist
    avatar = models.FilePathField(blank=True) # Hier sollte der Pfad zum Avatar gespeichert werden

    altersgruppe = models.ForeignKey(
        Altersgruppe,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="personen"
    )

    rolle = models.ForeignKey(
        "Rolle",
        related_name='person',
        on_delete=models.PROTECT)

    projekte = models.ManyToManyField(
        Projekt,
        blank=True,
        through="ProjektPerson",
        related_name="personen",
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'plz', 'rolle', 'sprache']

    def __str__(self) -> str:
        return f"{self.email} ({self.first_name} {self.last_name})"