from rest_framework import viewsets, mixins, generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.reverse import reverse
from rest_framework.permissions import BasePermission, IsAuthenticated, SAFE_METHODS, AllowAny

from zumi_rest_api.models import Person, Projekt, Projektstatus, Rolle
from zumi_rest_api.JunctionModels import  ProjektPerson
from zumi_rest_api.serializers import  (ProjektSerializer,
                                        CreatePersonSerializer,
                                        ProjektPersonSerializer,
                                        PersonSerializer, ProjektstatusSerializer, RolleSerializer)

# API-ViewSets für die verschiedenen Modelle
# Diese ViewSets erlauben CRUD-Operationen (Create, Read, Update, Delete) auf den jeweiligen Modellen

class ProjektViewSet(viewsets.ModelViewSet):   
    """
    API-Endpoint der es erlaubt, Projekte zu erstellen, zu listen, zu aktualisieren und zu löschen.
    """
    queryset = Projekt.objects.all()
    serializer_class = ProjektSerializer

class PersonProjektViewSet(viewsets.ModelViewSet):
    """
    API-Endpoint der es erlaubt, Person-Projekt-Zuordnungen zu erstellen, zu listen, zu aktualisieren und zu löschen.
    """
    queryset = ProjektPerson.objects.all()
    serializer_class = ProjektPersonSerializer

class UpdatePersonViewSet(mixins.UpdateModelMixin, 
                          mixins.DestroyModelMixin,
                          viewsets.GenericViewSet):
    """
    API-Endpoint der es erlaubt, Benutzer zu aktualisieren und zu löschen.
    """
    queryset = Person.objects.all() # type: ignore
    serializer_class = PersonSerializer

class PersonViewSet(mixins.ListModelMixin,
                    mixins.UpdateModelMixin,
                    mixins.DestroyModelMixin,
                    mixins.RetrieveModelMixin,
                    viewsets.GenericViewSet):
    """
    API-Endpoint der es erlaubt, Benutzer zu listen.
    """
    queryset = Person.objects.all() # type: ignore
    permission_classes = [IsAuthenticated]
    serializer_class = PersonSerializer

class CreatePersonViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    """
    API-Endpoint der es erlaubt, Benutzer zu erstellen.
    Wir benutzen die email-Adresse als eindeutigen Identifikator für die Authentifizierung.
    ´first_name´ kann als frei wählbarer Username verwendet werden.

    Nutzung z.B. mit curl: 
    curl -X POST http://localhost:8000/api/create_person/ \
    -H "Content-Type: application/json" \
    -d '{
    "email": "test@example.com",
    "first_name": "test",
    "password": "supergeheim",
    "plz": "10115",
    "rolle": "Einwohner",
    "sprache": "deutsch"
}'

    """
    queryset = Person.objects.all() # type: ignore
    permission_classes= [AllowAny]
    serializer_class = CreatePersonSerializer

class ProjektstatusCreateView(mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Projektstatus.objects.all()
    serializer_class = ProjektstatusSerializer

class RolleCreateView(mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Rolle.objects.all()
    serializer_class = RolleSerializer

# API-Root-View, von hier aus können alle Endpoints erreicht werden
@api_view(['GET'])
def getData(request):
    return Response({
        'projekte': reverse('projekt-list', request=request),
        'person_projekt': reverse('person_projekt-list', request=request),
        'personen': reverse('personen-list', request=request),
        'create_person': reverse('create_person-list', request=request),
        'token_obtain_pair': reverse('token_obtain_pair', request=request),
        'token_refresh': reverse('token_refresh', request=request),
        'api_root': reverse('api-root', request=request),
    })

