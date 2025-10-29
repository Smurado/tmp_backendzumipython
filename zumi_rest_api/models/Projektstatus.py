from django.db import models

class Projektstatus(models.Model):
    bezeichnung = models.CharField(max_length=255)

    def __str__(self) -> str:
        return self.bezeichnung