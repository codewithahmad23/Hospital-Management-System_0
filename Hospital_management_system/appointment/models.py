from django.db import models
from account.models import User
from patient.models import PatientInfo
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
# Create your models here.

class DoctorProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    
    specialization=models.CharField(max_length=100)
    years_of_experience=models.IntegerField(default=0,validators=[MinValueValidator(0)])
    fee=models.DecimalField(max_digits=10,decimal_places=2,validators=[MinValueValidator(0)])
    is_active=models.BooleanField(default=True)

    def __str__(self):
        return self.user.username
    

class DoctorSchedule(models.Model):
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE)
    
    DAY_CHOICES = [
        ('MON', 'Monday'),
        ('TUE', 'Tuesday'),
        ('WED', 'Wednesday'),
        ('THU', 'Thursday'),
        ('FRI', 'Friday'),
        ('SAT', 'Saturday'),
        ('SUN', 'Sunday'),
    ]

    day = models.CharField(max_length=3, choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f'{self.doctor.user.username} - {self.day}'
    
    
    def clean(self):
        if self.start_time>=self.end_time:
            raise ValidationError("Start time must be less than end time")
        
        qs=DoctorSchedule.objects.filter(doctor=self.doctor,day=self.day)
        if self.pk:
            qs=qs.exclude(pk=self.pk)
            
        for schedule in qs:
            if (self.start_time < schedule.end_time and self.end_time > schedule.start_time):
                raise ValidationError("Schedule overlaps with existing schedule")
                                              
            
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args,**kwargs)
            
             
    
class Appointment(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
        ('COMPLETED', 'Completed'),
    ]
    
    patient = models.ForeignKey(PatientInfo, on_delete=models.CASCADE,related_name='appointments')
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE,related_name='appointments')
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    reason = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ['doctor', 'date', 'time']
        
        
    def clean(self):
        now=timezone.now()
        if self.date<now.date():
            raise ValidationError("Appointment date cannot be in the past")
        if self.date==now.date() and self.time<now.time():
            raise ValidationError("Appointment time cannot be in the past")
        if not self.doctor.is_active:
            raise ValidationError("Doctor is not active")
        
        day=self.date.strftime('%a').upper()
        is_available=DoctorSchedule.objects.filter(doctor=self.doctor,day=day,start_time__lte=self.time,end_time__gte=self.time).exists()
        if not is_available:
            raise ValidationError("Doctor is not available at this time")
        
        # patient double booking check
        qs=Appointment.objects.filter(patient=self.patient,date=self.date,time=self.time)
        if self.pk:
            qs=qs.exclude(pk=self.pk)
        if qs.exists():
            raise ValidationError("You already have an appointment at this time")
        
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
        
        
    def __str__(self):
        return f'{self.patient.user.username} - {self.doctor.user.username}'