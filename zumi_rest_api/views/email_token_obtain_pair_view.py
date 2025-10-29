from rest_framework import viewsets, mixins
from zumi_rest_api.serializers import EmailTokenObtainPairSerializer
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView

class EmailTokenObtainPairView(TokenObtainPairView):
    """
    API-Endpoint der es erlaubt, ein JWT-Token zu erhalten, das auf der E-Mail-Adresse basiert.
    """
    permission_classes= [AllowAny]  # Jeder kann diesen Endpoint aufrufen, um ein Token zu erhalten
    serializer_class = EmailTokenObtainPairSerializer