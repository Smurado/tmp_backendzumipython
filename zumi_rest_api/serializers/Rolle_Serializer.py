from rest_framework import serializers

from zumi_rest_api.models import Rolle

class RolleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rolle
        fields = ['id', 'beschreibung']