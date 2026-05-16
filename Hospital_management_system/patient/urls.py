from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PatientInfoViewSet, PatientDocumentViewSet, MedicalRecordViewSet

router = DefaultRouter()

router.register(r'patients', PatientInfoViewSet)
router.register(r'documents', PatientDocumentViewSet)
router.register(r'medical-records', MedicalRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
]