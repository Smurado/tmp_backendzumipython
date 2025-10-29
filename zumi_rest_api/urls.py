from django.urls import path, include

from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from zumi_rest_api import views

# Erzeuge enen Router und registriere die ViewSets
router: DefaultRouter = DefaultRouter()
router.register(r'projekte', views.ProjektViewSet, basename='projekt')
router.register(r'person_projekt', views.PersonProjektViewSet, basename='person_projekt')
router.register(r'personen', views.PersonViewSet, basename='personen')
router.register(r'update_person', views.UpdatePersonViewSet, basename='update_person')
router.register(r'create_person', views.CreatePersonViewSet, basename='create_person')
router.register(r'projektstatus', views.ProjektstatusCreateView, basename='projektstatus')
router.register(r'rolle', views.RolleCreateView, basename='rolle')

urlpatterns: list = [
    path('api/data/', include(router.urls)),
    path('api/token/', views.EmailTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/', views.getData, name='api-root'),
]