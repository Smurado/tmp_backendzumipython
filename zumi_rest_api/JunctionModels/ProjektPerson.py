from django.db import models
from zumi_rest_api.models.Projekt import Projekt
from zumi_rest_api.models.Person import Person

class ProjektPerson(models.Model):
   projekt = models.ForeignKey(
       Projekt,
       on_delete=models.PROTECT,
       related_name="projekt_person_entries"
   )
   person = models.ForeignKey(
       Person,
       on_delete=models.PROTECT,
       related_name="projekt_person_entries"
   )

   class Meta:
       unique_together = [['projekt', 'person']]

   def __str__(self) -> str:
       return f"{self.projekt.name} - {self.person.username} ({self.person.first_name} {self.person.last_name})"