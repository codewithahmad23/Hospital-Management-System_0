from django.shortcuts import render
from rest_framework import viewsets,permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from .models import DoctorProfile,DoctorSchedule,Appointment
from .serializers import DoctorProfileSerializer,DoctorScheduleSerializer,CreateAppointmentsSerializer,AppointmentStatusSerializer,AppointmentSerializer
from .permissions import IsAdmin,IsDoctor,IsOwner,IsPatient

# Create your views here.

class DoctorProfileViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated, IsDoctor]
    serializer_class = DoctorProfileSerializer

    def perform_create(self, serializer):
        user = self.request.user

        if DoctorProfile.objects.filter(user=user).exists():
            raise PermissionDenied("Profile already exists")

        serializer.save(user=user)

    def get_queryset(self):
        user = self.request.user

        if user.is_staff or user.is_superuser:
            return DoctorProfile.objects.all()

        return DoctorProfile.objects.filter(user=user)
        
    
class DoctorScheduleViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated, IsDoctor]
    serializer_class = DoctorScheduleSerializer

    def perform_create(self, serializer):
        doctor = self.request.user.doctorprofile
        serializer.save(doctor=doctor)

    def get_queryset(self):
        user = self.request.user

        if user.is_staff or user.is_superuser:
            return DoctorSchedule.objects.all()

        doctor = getattr(user, 'doctorprofile', None)
        if not doctor:
            return DoctorSchedule.objects.none()

        return DoctorSchedule.objects.filter(doctor=doctor)
    
    
    
class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'create':
            return CreateAppointmentsSerializer

        if self.action in ['update', 'partial_update']:
            return AppointmentStatusSerializer

        return AppointmentSerializer

    def get_queryset(self):
        user = self.request.user

        if user.is_staff or user.is_superuser:
            return Appointment.objects.all()

        if hasattr(user, 'doctorprofile'):
            return Appointment.objects.filter(doctor=user.doctorprofile)

        if hasattr(user, 'patientinfo'):
            return Appointment.objects.filter(patient=user.patientinfo)

        return Appointment.objects.none()

    def perform_create(self, serializer):
        patient = getattr(self.request.user, 'patientinfo', None)

        if not patient:
            raise PermissionDenied("Only patients can create appointments")

        serializer.save(patient=patient)

    def perform_update(self, serializer):
        user = self.request.user

        if hasattr(user, 'patientinfo'):
            raise PermissionDenied("Patients cannot update appointments")

        if hasattr(user, 'doctorprofile'):
            if serializer.instance.doctor != user.doctorprofile:
                raise PermissionDenied("Not allowed")

        serializer.save()
            
    
    
    
    