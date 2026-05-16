from rest_framework import serializers
from .models import User
from django.contrib.auth.password_validation import validate_password

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,required=True,validators=[validate_password])
    confirm_password=serializers.CharField(write_only=True,required=True)
    
    class Meta:
        model=User
        fields=['username','email','password','confirm_password','first_name','last_name','role','gender','date_of_birth','address','phone_number']
        
        
    def validate(self, attrs):
        if attrs['password']!=attrs['confirm_password']:
            raise serializers.ValidationError({"password": "Passwords do not match!"} )
        return attrs
    
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        user=User.objects.create_user(**validated_data)
        return user
        
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','email','first_name','last_name','role','gender','date_of_birth','address','phone_number','created_at']
        
        read_only_fields=['id','email','created_at','role']
        
        
        
        
class UpdateProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['first_name','last_name','gender','date_of_birth','address','phone_number']
        
        
class ChangePasswordSerializer(serializers.Serializer):
    old_password=serializers.CharField(write_only=True,required=True)
    new_password=serializers.CharField(write_only=True,required=True,validators=[validate_password])
    new_confirm_password=serializers.CharField(write_only=True,required=True)
    
    
    def validate_old_password(self,value):
        request=self.context.get('request')
        if not request or not request.user or not request.user.is_authenticated:
            raise serializers.ValidationError('authenticaton required')
        user=request.user
        
        if not user.check_password(value):
            raise serializers.ValidationError({"old_password": "Wrong password"})
        return value
    
    
    def validate(self,attrs):
        if attrs['new_password']!=attrs['new_confirm_password']:
            raise serializers.ValidationError({"new_password": "Passwords do not match!"})
        attrs.pop('new_confirm_password')
        return attrs
    
    def save(self, **kwargs):
        request = self.context.get('request')
        user = request.user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(min_length=3,max_length=10)
    password = serializers.CharField(write_only=True)
    
    def validate(self, data):
        if not data.get('username') or not data.get('password'):
            raise serializers.ValidationError('username and password required!')
        return data