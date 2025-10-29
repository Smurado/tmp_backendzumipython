from django.db import models

class Altersgruppe(models.Model):
    AlterMin = models.CharField(max_length=3)
    AlterMax = models.CharField(max_length=3)

    def __str__(self) -> str:
        return f'von {self.min} bis {self.max} Jahre'