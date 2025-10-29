from django.db import models
from zumi_rest_api.models.Person import Person

class Beitrag(models.Model):
   beschreibung = models.CharField(max_length=255)

   personen = models.ManyToManyField(
       Person,
       through='PersonBeitrag',
       related_name="beitraege"
   )

   def __str__(self) -> str:
       return self.beschreibung