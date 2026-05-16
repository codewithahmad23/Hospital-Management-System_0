from django.contrib import admin
from .models import Prescription,Medicine,LabReport,LabTest
# Register your models here.

class PrescriptionAdmin(admin.ModelAdmin):
    list_display=['appointment','created_by','notes']
    search_fields=['appointment__id']
admin.site.register(Prescription,PrescriptionAdmin)


class MedicineAdmin(admin.ModelAdmin):
    list_display=['name','dosage','frequency','duration']
    search_fields=['name']
    list_filter=['name']
    
admin.site.register(Medicine,MedicineAdmin)


class LabTestAdmin(admin.ModelAdmin):
    list_display=['test_name','created_at']
    search_fields=['test_name']
    list_filter=['test_name']
    
admin.site.register(LabTest,LabTestAdmin)


class LabReportAdmin(admin.ModelAdmin):
    list_display=['labtest','uploaded_by','created_at']
    search_fields=['labtest__test_name']
    
admin.site.register(LabReport,LabReportAdmin)