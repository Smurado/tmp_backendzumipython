from django.test import TestCase
from django.contrib.auth import hashers

from rest_framework.test import APITestCase
from .models import Person
from .models import Rolle

class CreatePersonViewSetTestCase(APITestCase):

    def setUp(self):
        # stelle sicher, dass Rollen-Optionen Existieren
        Rolle.objects.get_or_create(beschreibung='Einwohner')

    def test_create_person_with_valid_data(self):
        '''
        Teste das Erstellen einer Person mit korrekten Daten.

        '''
        url = '/api/data/create_person/'
        valid_data = {
            'email': 'testuser@test.de',
            'password': 'testpassword',
            'first_name': 'Test',
            'plz': '12345',
            'rolle': 'Einwohner',
            'sprache': 'deutsch',
        }
        response = self.client.post(url, valid_data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertTrue(Person.objects.filter(email='testuser@test.de').exists())

    def test_create_person_with_missing_data(self):
        '''
        Teste das Erstellen einer Person mit fehlenden Daten.
        '''
        url = '/api/data/create_person/'
        invalid_data = {
            'email': '',
            'password': '',
            'first_name': '',
            'plz': '',
            'rolle': '',
            'sprache': '',
        }
        response = self.client.post(url, invalid_data, format='json')
        self.assertEqual(response.status_code, 400)

    def test_create_person_with_inavlid_email(self):
        '''
        Teste das Erstellen einer Person mit falsch formatierter Email-Addresse.
        '''
        url = '/api/data/create_person/'
        invalid_data = {
            'email': 'testuser@test',
            'password': 'testpassword',
            'first_name': 'Test',
            'plz': '12345',
            'rolle': 'Einwohner',
            'sprache': 'deutsch',
        }
        response = self.client.post(url, invalid_data, format='json')
        self.assertEqual(response.status_code, 400)

    def test_passwort_Is_not_in_response(self):
        '''
        Teste das Erstellen einer Person mit Passwort, das nicht in der Antwort enthalten ist.
        '''
        url = '/api/data/create_person/'
        valid_data = {
            'email': 'testuser@test.de',
            'password': 'testpassword',
            'first_name': 'Test',
            'plz': '12345',
            'rolle': 'Einwohner',
            'sprache': 'deutsch',
        }
        response = self.client.post(url, valid_data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertNotIn('password', response.data)

    def test_create_person_with_duplicate_data(self):
        '''
        Teste das Erstellen einer Person mit bereits existierendem Daten.
        '''
        url = '/api/data/create_person/'
        valid_data = {
            'email': 'testuser@test.de',
            'password': 'testpassword',
            'first_name': 'Test',
            'plz': '12345',
            'rolle': 'Einwohner',
            'sprache': 'deutsch',
        }
        self.client.post(url, valid_data, format='json') 
        response = self.client.post(url, valid_data, format='json')
        self.assertEqual(response.status_code, 400)

    def test_create_person_with_existing_email(self):
        '''
        Teste das Erstellen einer Person mit bereits existierender Email-Addresse.
        '''
        url = '/api/data/create_person/'
        user1_data = {
            'email': 'test@testuser.de',
            'password': 'testpassword',
            'first_name': 'TestUser1',
            'plz': '12345',
            'rolle': 'Einwohner',
            'sprache': 'deutsch',
        }
        user2_data = {
            'email': 'test@testuser.de',
            'password': 'testpassword2',
            'first_name': 'TestUser2',
            'plz': '54321',
            'rolle': 'Einwohner',
            'sprache': 'deutsch',
        }
        self.client.post(url, user1_data, format='json')
        response = self.client.post(url, user2_data, format='json')
        self.assertEqual(response.status_code, 400)

    def test_passwort_is_hashed(self):
        '''
        Teste, ob das Passwort vor dem Speichern gehasht wird.
        '''
        url = '/api/data/create_person/'
        valid_data = {
            'email': 'testuser@test.de',
            'password': 'testpassword',
            'first_name': 'Test',
            'plz': '12345',
            'rolle': 'Einwohner',
            'sprache': 'deutsch',
        }
        self.client.post(url, valid_data, format='json') 
        person = Person.objects.get(email=valid_data['email']) 
        self.assertIsNotNone(person.password)
        self.assertNotEqual(person.password, valid_data["password"])

    def test_create_person_with_invalid_role(self):
        '''
        Teste das Erstellen einer Person mit ungültiger Rolle.
        '''
        url = '/api/data/create_person/'
        invalid_data = {
            'email': 'testuser@test.de',
            'password': 'testpassword',
            'first_name': 'Test',
            'plz': '12345',
            'rolle': 'König',
            'sprache': 'deutsch',
        }
        response = self.client.post(url, invalid_data, format='json')
        self.assertEqual(response.status_code, 400)

class EmailTokenObtainPairViewTestCase(APITestCase):
    '''
    Teste den EmailTokenObtainPairSerializer.
    '''
    def setUp(self):
        # stelle sicher, dass Rollen-Optionen Existieren
        self.einwohner, _ = Rolle.objects.get_or_create(beschreibung='Einwohner')
        # Erstelle einen Testbenutzer
        self.test_user = Person.objects.create(email='testuser@test.de',
                                               password=hashers.make_password('testpassword'),
                                               first_name='Test',
                                               plz='12345',
                                               rolle=self.einwohner,
                                               sprache='deutsch')
        
    def test_obtain_token_with_valid_credentials(self):
        '''
        Teste das Erhalten eines Tokens mit gültigen Anmeldedaten.
        '''
        url = '/api/token/'
        data = {
            'email': 'testuser@test.de',
            'password': 'testpassword',
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 200)

class CreatePersonSerializerTestCase(APITestCase):
    '''
    Teste den CreatePersonSerializer.
    '''
    def setUp(self):
        # stelle sicher, dass Rollen-Optionen Existieren
        Rolle.objects.get_or_create(beschreibung='Einwohner')

    def test_create_person_serializer_fields(self):
        '''
        Teste, ob der CreatePersonSerializer die richtigen Felder enthält.
        '''
        from .serializers import CreatePersonSerializer
        serializer = CreatePersonSerializer()
        self.assertIn('id', serializer.fields)
        self.assertIn('email', serializer.fields)
        self.assertIn('password', serializer.fields)
        self.assertIn('first_name', serializer.fields)
        self.assertIn('plz', serializer.fields)
        self.assertIn('rolle', serializer.fields)
        self.assertIn('sprache', serializer.fields)

class PersonSerializerTestCase(APITestCase):
    '''
    Teste den PersonSerializer.
    '''
    def setUp(self):
        # stelle sicher, dass Rollen-Optionen Existieren
        self.einwohner, _ = Rolle.objects.get_or_create(beschreibung='Einwohner')
        # Erstelle einen Testbenutzer
        self.test_user = Person.objects.create(email='testuser@test.de',
                                               password=hashers.make_password('testpassword'),
                                               first_name='Test',
                                               plz='12345',
                                               rolle=self.einwohner,
                                               sprache='deutsch')
        
    def test_person_serializer_fields(self):
        '''
        Teste, ob der PersonSerializer die richtigen Felder enthält.
        '''
        from .serializers import PersonSerializer
        serializer = PersonSerializer(instance=self.test_user)
        self.assertIn('id', serializer.data)
        self.assertIn('email', serializer.data)
        self.assertIn('first_name', serializer.data)
        self.assertIn('plz', serializer.data)
        self.assertIn('land', serializer.data)
        self.assertIn('ort', serializer.data)
        self.assertIn('sprache', serializer.data)
        self.assertIn('interessen', serializer.data)
        self.assertIn('staerken', serializer.data)
        self.assertIn('rolle', serializer.data)
        # Die folgenden Felder sind momentan nicht im Serializer enthalten
        # weil momentan keine Pfade für Avatare existieren, bzw. Rollen und 
        # Altersgruppen noch nicht implementiert sind.
        # self.assertIn('avatar', serializer.data)
        # self.assertIn('altersgruppe', serializer.data)
        # self.assertIn('projekte', serializer.data)

class PersonViewSetTestCase(APITestCase):
    '''
    Teste den PersonViewSet.
    '''
    def setUp(self):
        # stelle sicher, dass Rollen-Optionen Existieren
        self.einwohner, _ = Rolle.objects.get_or_create(beschreibung='Einwohner')
        # Erstelle einen Testbenutzer
        self.test_user = Person.objects.create(email='testuser@test.de',
                                               password=hashers.make_password('testpassword'),
                                               first_name='Test',
                                               plz='12345',
                                               rolle=self.einwohner,
                                               sprache='deutsch')
        
    def test_non_authenticated_user_cannot_access_person_list(self):
        '''
        Teste, ob nicht authentifizierte Benutzer nicht auf die Person-Liste zugreifen können.
        '''
        url = '/api/data/personen/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, 401)

    def test_authenticated_user_can_access_person_list(self):
        '''
        Teste, ob authentifizierte Benutzer auf die Person-Liste zugreifen können.
        '''
        url = '/api/data/personen/'
        token_url = '/api/token/'
        token_data = {
            'email': 'testuser@test.de',
            'password': 'testpassword',
        }
        token = self.client.post(token_url, token_data).data['access']
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + token)
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)