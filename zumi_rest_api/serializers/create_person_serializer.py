from django.contrib.auth import hashers
from rest_framework import serializers
from zumi_rest_api.models import Person
from zumi_rest_api.models import Rolle

class CreatePersonSerializer(serializers.ModelSerializer):
    '''
    Serializer für die Erstellung eines neuen Benutzers. 
    Dieser Serializer entält nur die Felder, die für die Erstellung eines Benutzers benötigt werden.
    '''
    password = serializers.CharField(write_only=True)
    # Rolle ist ein ForeignKey zu einem anderen Modell, daher verwenden wir SlugRelatedField
    # um den beschreibung-Wert anstelle der ID zu verwenden.
    rolle = serializers.SlugRelatedField(
        slug_field='beschreibung',
        queryset=Rolle.objects.all(),
    )
    class Meta:
        model = Person
        fields: list = ['id', 'email', 'password', 'first_name', 'plz', 'rolle', 'sprache',]

    def create(self, validated_data) -> Person:
        # Hashe das Passwort, bevor es gespeichert wird.
        validated_data['password'] = hashers.make_password(validated_data.get('password'))
        return Person.objects.create(**validated_data)