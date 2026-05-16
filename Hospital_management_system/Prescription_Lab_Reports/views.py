from django.shortcuts import render
from .models import LabReport,LabTest,Medicine,Prescription
from .serializers import LabReportSerializer,LabTestSerializer,MedicineSerializer,PrescriptionSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .permissions import IsDoctor,IsAdmin,IsPatient,IsOwner
# Create your views here.


class PrescriptionViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwner]
    serializer_class = PrescriptionSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            return Prescription.objects.all()

        if user.role == 'doctor':
            return Prescription.objects.filter(created_by=user)

        if user.role == 'patient':
            return Prescription.objects.filter(
                appointment__patient=user.patientinfo
            )

        return Prescription.objects.none()
        

        

class MedicineViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwner]
    serializer_class = MedicineSerializer

    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            return Medicine.objects.all()

        if user.role == 'doctor':
            return Medicine.objects.filter(prescription__created_by=user)

        if user.role == 'patient':
            return Medicine.objects.filter(
                prescription__appointment__patient=user.patientinfo
            )

        return Medicine.objects.none()
        

    
    
class LabTestViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwner]
    serializer_class = LabTestSerializer

    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            return LabTest.objects.all()

        if user.role == 'doctor':
            return LabTest.objects.filter(prescription__created_by=user)

        if user.role == 'patient':
            return LabTest.objects.filter(
                prescription__appointment__patient=user.patientinfo
            )

        return LabTest.objects.none()
 
    
class LabReportViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwner]
    serializer_class = LabReportSerializer

    def perform_create(self, serializer):
        serializer.save(uploaded_by=self.request.user)

    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            return LabReport.objects.all()

        if user.role == 'doctor':
            return LabReport.objects.filter(
                labtest__prescription__created_by=user
            )

        if user.role == 'patient':
            return LabReport.objects.filter(
                labtest__prescription__appointment__patient=user.patientinfo
            )

        return LabReport.objects.none()

    