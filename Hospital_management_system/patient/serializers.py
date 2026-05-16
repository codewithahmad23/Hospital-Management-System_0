from rest_framework import serializers
from .models import PatientDocument,PatientInfo,MedicalRecord

class PatientInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model=PatientInfo
        fields=[
              'id',
            'full_name',
            'blood_group',
            'weight',
            'height',
            'emergency_contact_name',
            'emergency_contact_phone',
            'emergency_relation',
            'is_active',
            'is_created',
        ]
        read_only_fields=['id','is_created',]
        
    def validate(self,data):
        
        if data.get('weight') is not None and data['weight']<=0:
            raise serializers.ValidationError("Weight must be positive")
            
        if data.get('height') is not None and data['height']<=0:
            raise serializers.ValidationError("Height must be positive")
        return data
        
        
class MedicalRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model=MedicalRecord
        fields='__all__'
        
    def validate(self, data):
        
        if not data.get('disease_name') or len(data['disease_name'].strip())<=4:
            raise serializers.ValidationError("Disease name too short")
        
        if not data.get('diagnosis') or not data['diagnosis'].strip():
            raise serializers.ValidationError("Diagnosis required")
        
        return data
    
    def validate_patient(self,value):
        if value.user!=self.context['request'].user:
            raise serializers.ValidationError('Not Allowed')
        return value


class PatientDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model=PatientDocument
        fields='__all__'
        
    
    def validate_file(self, value):
        allowed = ['.pdf', '.jpg', '.png']
        filename=value.name.lower()
        if not any(filename.endswith(ext) for ext in allowed):
            raise serializers.ValidationError("Only pdf or images allowed")
        return value
    
    def validate_patient(self,value):
        if value.user!=self.context['request'].user:
            raise serializers.ValidationError('Not Allowed')
        return value
    
        