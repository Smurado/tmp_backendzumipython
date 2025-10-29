from rest_framework import serializers

from zumi_rest_api.models import Projekt

class ProjektSerializer(serializers.ModelSerializer):
    class Meta:
        model: Projekt = Projekt
        # titelbild, bild, erklaerbild nicht enthalten, solange es keine Defaultbilder gibt.
        fields: list = ['id', 'name', 'beschreibung', 'plz', 'land', 'ort', 'vorbereitungszeit',
                        'umsetzungszeit', 'beginn', 'ende', 'projektstatus',]