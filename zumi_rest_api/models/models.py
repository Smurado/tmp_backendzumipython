from django.db import models




"""class SDGProjekt(models.Model):
    sdg = models.ForeignKey(SustainableDevelopmentGoal,
                            related_name='projekt',
                            on_delete=models.PROTECT)
    projekt = models.ForeignKey("Projekt",
                                 related_name='sdg',
                                 on_delete=models.PROTECT)
    
    def __str__(self) -> str:
        return f"{self.sdg.nummer}: {self.sdg.name} - {self.projekt.name}"
"""