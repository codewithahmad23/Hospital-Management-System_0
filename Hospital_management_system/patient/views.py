from django.shortcuts import render
from rest_framework import viewsets
from .models import MedicalRecord,PatientDocument,PatientInfo
from .serializers import MedicalRecordSerializer,PatientDocumentSerializer,PatientInfoSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError
from .permissions import IsAdmin,IsDoctor,IsOwner,IsPatient
from rest_framework.permissions import OR
# Create your views here.

class PatientInfoViewSet(viewsets.ModelViewSet):
    queryset=PatientInfo.objects.all()
    permission_classes=[IsAuthenticated]
    
    def get_permissions(self):
        if self.action=='create':
            return[IsPatient()]
        if self.action in ['update', 'partial_update', 'destroy']:
            return[IsOwner()]
        return [IsAuthenticated()]
    
    
    serializer_class=PatientInfoSerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    def get_queryset(self):
        user=self.request.user
        if user.is_admin() or user.is_doctor():
            return PatientInfo.objects.all()
        return PatientInfo.objects.filter(user=user)
    
    
class MedicalRecordViewSet(viewsets.ModelViewSet):
    permission_classes=[IsAuthenticated]
    queryset=MedicalRecord.objects.all()
    
    def get_permissions(self):
        if self.action=='create':
            return[IsPatient() | IsDoctor() | IsAdmin()]
        if self.action in ['update', 'destroy']:
            return [IsAdmin() | IsDoctor()]
        return [IsAuthenticated()]
    
    serializer_class=MedicalRecordSerializer
    
    def perform_create(self, serializer):
        user=self.request.user
        if user.is_patient():
            try:
                patient=user.patientinfo
            except PatientInfo.DoesNotExist:
                raise ValidationError('patient profile does not exist!')
        else:
            patient=serializer.validated_data.get('patient')
        if not patient:
            raise ValidationError('patient is required!')
            
        serializer.save(patient=patient)
                
    
    def get_queryset(self):
        user=self.request.user
        
        if user.is_admin() or user.is_doctor():
            return MedicalRecord.objects.all()
        return MedicalRecord.objects.filter(patient__user=user)
    
    
class PatientDocumentViewSet(viewsets.ModelViewSet):
    permission_classes=[IsAuthenticated]
    queryset=PatientDocument.objects.all()
    
    def get_permissions(self):
        if self.action=='create':
            return[IsPatient()]
        if self.action in ['update', 'destroy']:
            return [IsAdmin() | IsOwner()]
        return [IsAuthenticated()]
    
    serializer_class=PatientDocumentSerializer
    
    
    def perform_create(self, serializer):
        user = self.request.user
        
        try:
            if user.is_patient():
                patient = user.patientinfo
            else:
                patient = serializer.validated_data.get('patient')
                
            if not patient:
                raise ValidationError('patient is required!')

            serializer.save(patient=patient)

        except PatientInfo.DoesNotExist:
            raise ValidationError('patient profile does not exist!')
    
    def get_queryset(self):
        user=self.request.user
        
        if user.is_admin() or user.is_doctor():
            return PatientDocument.objects.all()
        return PatientDocument.objects.filter(patient__user=user)