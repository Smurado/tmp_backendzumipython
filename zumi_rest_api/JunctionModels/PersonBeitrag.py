from django.db import models
from zumi_rest_api.models.Beitrag import Beitrag
from zumi_rest_api.models.Person import Person

class PersonBeitrag(models.Model):
   beitrag = models.ForeignKey(
       Beitrag,
       on_delete=models.CASCADE,
       related_name="person_beitrag_entries"
   )
   person = models.ForeignKey(
       Person,
       on_delete=models.CASCADE,
       related_name="person_beitrag_entries"
   )

   class Meta:
       unique_together = [['beitrag', 'person']]

   def __str__(self) -> str:
       return f"{self.person} - {self.beitrag}"