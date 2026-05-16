from django.db import models
from appointment.models import Appointment
from account.models import User
from django.core.exceptions import ValidationError
# Create your models here.


class Invoice(models.Model):
    appointment=models.ForeignKey(Appointment,on_delete=models.CASCADE,related_name='invoices')
    generated_by=models.ForeignKey(User,on_delete=models.CASCADE)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    pdf_file=models.FileField(upload_to='invoices/',null=True,blank=True)
    STATUS=(
        ('paid','Paid'),
        ('generated', 'Generated'),
        ('pending','Pending')
    )
    
    status=models.CharField(max_length=9,choices=STATUS,default='pending')
    created_at=models.DateTimeField(auto_now_add=True)
    
    class Meta:
        constraints=[
            models.UniqueConstraint(fields=['appointment'],name='unique_invoice_per_appointment')
        ]
    
    def __str__(self):
        return f'{self.generated_by.username} -{(self.amount)}'
    
    
    def clean(self):
        if self.amount<=0:
            raise ValidationError('Bill amount must be greater than 0!')
        if Invoice.objects.filter(appointment=self.appointment).exclude(id=self.id).exists():
            raise ValidationError('invoice already exists for this appointment!')
                
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
        
        
class FeeStructure(models.Model):
    class ConsultationType(models.TextChoices):
        NEW='new','New Consultation'
        FOLLOWUP='following','Follow Up'
    doctor=models.ForeignKey(User,on_delete=models.CASCADE)
    consultation_type=models.CharField( max_length=10,choices=ConsultationType.choices)
    fee=models.DecimalField(max_digits=10,decimal_places=2)
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    
    class Meta:
        constraints=[
            models.UniqueConstraint(
                fields=['doctor','consultation_type'],
                name='unique_doctor_fee_type'
            )
            
        ]
        
    def __str__(self):
        return f'{self.doctor.username}-{self.consultation_type}-{self.fee}'
    
    def clean(self):
        if self.fee<0:
            raise ValidationError('fee must be greater than zero!')
        if not self.doctor:
            raise ValidationError('Doctor is requires!')
        if not self.consultation_type:
            raise ValidationError("Consultation type is required")
    def save(self,*args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    


    
    
