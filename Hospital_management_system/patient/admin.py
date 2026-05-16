from django.contrib import admin
from .models import PatientDocument, PatientInfo, MedicalRecord


class PatientInfoAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'full_name', 'blood_group', 'emergency_contact_phone']
    search_fields = ['full_name', 'user__username']
    list_filter = ['blood_group']
    

admin.site.register(PatientInfo, PatientInfoAdmin)


class PatientDocumentAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'patient']
    search_fields = ['title', 'patient__full_name']


admin.site.register(PatientDocument, PatientDocumentAdmin)


class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ['id', 'patient', 'disease_name', 'diagnosis', 'treatment']
    search_fields = ['disease_name', 'patient__full_name']
    list_filter = ['disease_name']


admin.site.register(MedicalRecord, MedicalRecordAdmin)