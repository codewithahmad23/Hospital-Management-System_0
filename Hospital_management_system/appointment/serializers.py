from rest_framework import serializers
from .models import DoctorProfile,DoctorSchedule,Appointment
from rest_framework.exceptions import ValidationError
from django.utils import timezone
from datetime import datetime


class DoctorProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorProfile
        fields = ['id', 'user', 'specialization', 'years_of_experience', 'fee', 'is_active']
        read_only_fields = ['user']

    def validate_years_of_experience(self, value):
        if value < 0:
            raise serializers.ValidationError("Experience cannot be negative")
        return value

    def validate_fee(self, value):
        if value < 0:
            raise serializers.ValidationError("Fee cannot be negative")
        return value

class DoctorScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorSchedule
        fields = ['id', 'doctor', 'day', 'start_time', 'end_time']
        read_only_fields = ['doctor']

    def validate(self, data):

        # 1. time validation
        if data['start_time'] >= data['end_time']:
            raise serializers.ValidationError("Start time must be less than end time")

        # 2. FIXED doctor selection (create vs update safe)
        if self.instance:
            doctor = self.instance.doctor
        else:
            doctor = getattr(self.context['request'].user, 'doctorprofile', None)

        if not doctor:
            raise serializers.ValidationError("Doctor profile not found or user is not a doctor")

        # 3. overlap check
        qs = DoctorSchedule.objects.filter(
            doctor=doctor,
            day=data['day']
        )

        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)

        for obj in qs:
            if (
                data['start_time'] < obj.end_time and
                data['end_time'] > obj.start_time
            ):
                raise serializers.ValidationError("Schedule overlaps with existing slot")

        return data
        


class CreateAppointmentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['doctor', 'date', 'time', 'reason']

    def validate(self, data):

        request = self.context['request']

        # 1. safe patient fetch (ROLE SAFE)
        patient = getattr(request.user, 'patientinfo', None)
        if not patient:
            raise serializers.ValidationError("Only patients can book appointments")

        # 2. past date/time check (TIMEZONE SAFE)
        appointment_dt = datetime.combine(data['date'], data['time'])
        appointment_dt = timezone.make_aware(appointment_dt)

        now = timezone.now()

        if appointment_dt <= now:
            raise serializers.ValidationError("Past date/time not allowed")

        # 3. doctor availability check (schedule match)
        day = data['date'].strftime('%a').upper()

        is_available = DoctorSchedule.objects.filter(
            doctor=data['doctor'],
            day=day,
            start_time__lte=data['time'],
            end_time__gte=data['time']
        ).exists()

        if not is_available:
            raise serializers.ValidationError("Doctor not available at this time")

        # 4. duplicate appointment check (patient + doctor safety)
        if Appointment.objects.filter(
            patient=patient,
            doctor=data['doctor'],
            date=data['date'],
            time=data['time']
        ).exists():
            raise serializers.ValidationError("You already booked this slot")

        # 5. doctor conflict check (IMPORTANT FIX)
        if Appointment.objects.filter(
            doctor=data['doctor'],
            date=data['date'],
            time=data['time']
        ).exists():
            raise serializers.ValidationError("Doctor already has an appointment at this time")

        return data
    
    
class AppointmentStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['status']
    
class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id', 'doctor', 'date', 'time', 'status', 'patient', 'reason']
        read_only_fields = ['status', 'patient']

    def validate_status(self, value):
        allowed = ['PENDING', 'APPROVED', 'REJECTED', 'COMPLETED']

        if value not in allowed:
            raise serializers.ValidationError("Invalid status")

        return value