from django.contrib import admin
from .models import Appointment,DoctorProfile,DoctorSchedule
# Register your models here.

@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'specialization', 'years_of_experience', 'fee', 'is_active')
    search_fields = ('user__username', 'specialization')
    list_filter = ('is_active', 'specialization')
    
@admin.register(DoctorSchedule)
class DoctorScheduleAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctor', 'day', 'start_time', 'end_time')
    list_filter = ('day',)
    search_fields = ('doctor__user__username',)
    
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctor', 'patient', 'date', 'time', 'status')
    list_filter = ('status', 'date')
    search_fields = ('doctor__user__username', 'patient__user__username')