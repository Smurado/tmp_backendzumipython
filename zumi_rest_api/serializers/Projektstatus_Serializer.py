from rest_framework import serializers

from zumi_rest_api.models import Projektstatus

class ProjektstatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projektstatus
        fields = ['id', 'bezeichnung']
