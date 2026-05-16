from .models import Prescription,LabReport,LabTest,Medicine
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

class PrescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model=Prescription
        fields=["appointment","created_by","notes","created_at"]
        read_only_fields=["created_by","created_at"]
        
    def validate_appointment(self, value):
        request=self.context.get("request")
        if not request or not request.user:
            raise serializers.ValidationError("Invalid request context")
        
        if value.patient!=request.user:
            raise serializers.ValidationError("this appointment is not for you!")
        qs=Prescription.objects.filter(appointment=value)
        if self.instance:
            qs=qs.exclude(id=self.instance.id)
        if qs.exists():
            raise serializers.ValidationError("prescription already exists for this appointment!")
        return value
    
    def validate_notes(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("notes are required!")
        return value
    
        
             

class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model=Medicine
        fields=["prescription","name","dosage","frequency","duration","instructions"]
        
    def validate_name(self, value):
        if not value or len(value.strip())<4:
            raise serializers.ValidationError('medicine name required! or Invalid name')
        return value
    def validate_frequency(self,value):
        if not value or not value.strip():
            raise serializers.ValidationError('Invalid dosage frequency of medicine!')
        return value
    
    def validate_prescription(self,value):
        request=self.context.get("request")
        if not request or not request.user:
            raise serializers.ValidationError("Invalid request")
        
        if value.created_by!=request.user:
            raise serializers.ValidationError("Not allowed to use this precription")
        return value
    
               

    
class LabTestSerializer(serializers.ModelSerializer):
    class Meta:
        model=LabTest
        fields=["prescription","test_name","description","created_at"]
        read_only_fields=["created_at"]
        
    def validate_prescription(self,value):
        request=self.context.get("request")
        if not request or not request.user:
            raise serializers.ValidationError("Invalid request1")
        if value.prescription.created_by!=request.user:
            raise serializers.ValidationError("Not allowed")
        return value
        
    def validate_test_name(self,value):
        if not value or not value.strip():
            raise serializers.ValidationError("test name required!!")
        value=value.strip()
        if len(value)<4:
            raise serializers.ValidationError("name too short")
        return value
    def validate(self, attrs):
        prescription=attrs.get("prescription")
        test_name=attrs.get("test_name")
        
        if not test_name:
            raise serializers.ValidationError("test_name required!")
        test_name=test_name.strip()
                
        if LabTest.objects.filter(prescription=prescription,test_name__iexact=test_name.strip()).exists():
            raise serializers.ValidationError("Test already exists for this prescription!")
        return attrs        
        

    
class LabReportSerializer(serializers.ModelSerializer):
    class Meta:
        model=LabReport
        fields=["labtest","report_file","result","created_at","uploaded_by"]
        
        read_only_fields=["created_at","uploaded_by"]
        
    def validate_labtest(self,value):
        request=self.context.get("request")
        
        if not request or not request.user:
            raise serializers.ValidationError("Invalid request!")
        if value.prescription.created_by!=request.user:
            raise serializers.ValidationError("Not Allowed!")
        return value
    
    def   validate_report_file(self,value):
        if not value:
            raise serializers.ValidationError("file required!")
        if value.size >5*1024*1024:
            raise serializers.ValidationError("file size is too large!")
        return value
        
        
