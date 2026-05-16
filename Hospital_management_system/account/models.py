from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from datetime import date
from django.core.exceptions import ValidationError
# Create your models here.

class User(AbstractUser):
    ROLE_CHOICE=(
        ('ADMIN','Admin'),
        ('DOCTOR','Doctor'),
        ('PATIENT','Patient'),
        ('RECEPTIONIST','Receptionist')
    )
    
    role=models.CharField(max_length=20,choices=ROLE_CHOICE,default='PATIENT')
    email=models.EmailField(unique=True,db_index=True)
    phone_number=PhoneNumberField(null=True,blank=True)
    profile_pic=models.ImageField(upload_to='profile_pic/',null=True,blank=True)
    GENDER_CHOICE=(
        ('MALE','Male'),
        ('FEMALE','Female'),
        ('OTHER','Other')
    )
    gender=models.CharField(max_length=10,choices=GENDER_CHOICE,blank=True,null=True)
    address=models.TextField(blank=True,null=True)
    date_of_birth=models.DateField(blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    
    def clean(self):
        if self.date_of_birth:
            if self.date_of_birth>date.today():
                raise ValidationError("Date of birth cannot be in the future")
    
    def __str__(self):
        return f'{self.username}  ({self.role})'
    
    
    def is_admin(self):
        return self.role=='ADMIN'
    
    def is_doctor(self):
        return self.role=='DOCTOR'
    
    def is_patient(self):
        return self.role=='PATIENT'
     
    def is_receptionist(self):
        return self.role=='RECEPTIONIST'
    
 