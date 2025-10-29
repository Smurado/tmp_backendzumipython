from rest_framework import serializers

from zumi_rest_api.models import Person

class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields: list = ['id', 'email', 'first_name', 'last_name', 'plz',
                        'land', 'ort', 'sprache', 'interessen', 'staerken', 
                        'rolle']