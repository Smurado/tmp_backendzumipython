from rest_framework import serializers

from zumi_rest_api.JunctionModels import ProjektPerson

# Serializer für die Api.

class ProjektPersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjektPerson
        fields: list = ['id', 'person', 'projekt']