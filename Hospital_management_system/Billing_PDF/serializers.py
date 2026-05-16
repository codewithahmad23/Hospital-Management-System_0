from rest_framework import serializers
from .models import Invoice
from rest_framework.exceptions import ValidationError

class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model=Invoice
        fields=['id','appointment','generated_by','pdf_file','amount','status','created_at']
        read_only_fields=['generated_by','pdf_file','amount','status','created_at']
        

    def validate_appointment(self, value):
        if Invoice.objects.filter(appointment=value).exists():
            raise serializers.ValidationError('Invoice for this appointment is already exists!')
        return value
            
        