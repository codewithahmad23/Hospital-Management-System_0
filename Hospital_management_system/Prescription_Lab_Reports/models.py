from django.db import models
from appointment.models import Appointment
from account.models import User
from django.core.exceptions import ValidationError
# Create your models here.

class Prescription(models.Model):
    appointment=models.ForeignKey(Appointment,on_delete=models.CASCADE,related_name='prescriptions')
    created_by=models.ForeignKey(User,on_delete=models.CASCADE)
    notes=models.TextField(blank=False,null=False)
    created_at=models.DateTimeField(auto_now_add=True)
    
    def clean(self):
        if not self.notes or self.notes.strip()=="":
            raise ValidationError('Notes are required!')
        
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
           
    
class Medicine(models.Model):
    prescription=models.ForeignKey(Prescription,on_delete=models.CASCADE,related_name='medicines')
    name=models.CharField(max_length=300)
    dosage=models.CharField(max_length=100)
    frequency=models.CharField(max_length=100)
    duration=models.CharField(max_length=100)
    instructions=models.TextField(blank=True,null=True)
    
    
    def clean(self):
        if not self.name or len(self.name.strip())<4:
            raise ValidationError('medicines name required! or Invalid name')
        if not self.prescription:
            raise ValidationError('prescription required!')
        if not any(char.isdigit() for char in self.dosage):
            raise ValidationError('Invalid dosage')
        if not self.frequency.strip():
            raise ValidationError('frequency farmat is Invalid!')
    
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args,**kwargs)
    
    
class LabTest(models.Model):
    prescription=models.ForeignKey(Prescription,on_delete=models.CASCADE,related_name='lab_tests')
    test_name=models.CharField(max_length=300)
    description=models.TextField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    
    def clean(self):
        if not self.test_name:
            raise ValidationError('Test name is required!')
        if not self.prescription:
            raise ValidationError('prescription isrequired!')
        
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args,**kwargs)
    
    
class LabReport(models.Model):
    labtest=models.ForeignKey(LabTest,on_delete=models.CASCADE,related_name='reports')
    report_file=models.FileField(upload_to='lab_reports/')
    result=models.TextField(null=True,blank=True)
    
    uploaded_by=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    
    
    def clean(self):
        if not self.labtest:
            raise ValidationError('Lab Tests are required!')
        if not self.report_file:
            raise ValidationError('Report files are required!')
        
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)