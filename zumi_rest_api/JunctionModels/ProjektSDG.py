from django.db import models
from zumi_rest_api.models.SDG import SustainableDevelopmentGoal
from zumi_rest_api.models.Projekt import Projekt

class ProjektSDG(models.Model):
   sdg = models.ForeignKey(
       SustainableDevelopmentGoal,
       on_delete=models.CASCADE,
       related_name="projekte_sdg_entries"
   )
   projekt = models.ForeignKey(
       Projekt,
       on_delete=models.CASCADE,
       related_name="projekte_sdg_entries"
   )

   class Meta:
       unique_together = [['sdg', 'projekt']]

   def __str__(self) -> str:
       return f"{self.projekt} - SDG {self.sdg.nummer}"