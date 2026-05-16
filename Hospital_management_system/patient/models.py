from django.db import models
from account.models import User
from phonenumber_field.modelfields import PhoneNumberField
from django.core.exceptions import ValidationError
# Create your models here.
class PatientInfo(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    full_name=models.CharField(max_length=100)
    # Medical info 
    BLOOD_GROUP_CHOICES = [
    ('A+', 'A+'),
    ('A-', 'A-'),
    ('B+', 'B+'),
    ('B-', 'B-'),
    ('O+', 'O+'),
    ('O-', 'O-'),
    ('AB+', 'AB+'),
    ('AB-', 'AB-'),
]
    blood_group=models.CharField(max_length=4,choices=BLOOD_GROUP_CHOICES,blank=True,null=True)
    weight=models.FloatField(blank=True,null=True)
    height=models.FloatField(blank=True,null=True)
    
    # Emergency info
    emergency_contact_name=models.CharField(max_length=100)
    emergency_contact_phone=PhoneNumberField(blank=True,null=True)
    emergency_relation=models.CharField(max_length=100)
    
    # system fields
    is_active=models.BooleanField(default=True)
    is_created=models.DateTimeField(auto_now_add=True)
    
    
    def clean(self):
        if self.weight is not None and self.weight<=0:
            raise ValidationError('weight invalid')
        
        if self.height is not None and self.height<=0:
            raise ValidationError('height invalid')
        
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


class MedicalRecord(models.Model):
    patient = models.ForeignKey(PatientInfo, on_delete=models.CASCADE)
    disease_name = models.CharField(max_length=100)
    symptoms = models.TextField()
    diagnosis = models.TextField()
    treatment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def clean(self):
        if not self.disease_name or len(self.disease_name.strip())<=4:
            raise ValidationError('disease name is too short ')
        
        if not self.diagnosis or not  self.diagnosis.strip():
            raise ValidationError('diagnosis is required!')
        
    def save(self,*args,**kwargs):
        self.full_clean()
        super().save(*args,**kwargs)
    
class PatientDocument(models.Model):
    patient = models.ForeignKey(PatientInfo, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to="patient_docs/")
    
    
    def clean(self):
        if not self.file:
            raise ValidationError('file is required!')
        
        allowed = ['.pdf', '.jpg', '.png']
        if not any(self.file.name.lower().endswith(ext)for ext in allowed):
            raise ValidationError('Only pdf or images are allowed')
    
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    