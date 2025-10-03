from rest_framework import serializers
from .models import User, UserProfile

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','email','first_name','last_name','username',
                'is_active','date_joined']
        
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields=['id','user','phone_number','address','date_of_birth','created_at','updated_at']
        
        
class UserWithProfileSerializer(serializers.ModelSerializer):
    profile=UserProfileSerializer(read_only=True)
    class Meta:
        model=User 
        fields=['id','email','first_name','last_name','username',
                'is_active','date_joined','profile']
        
        
class UserRegistrationSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,min_length=8)
    password_confirm=serializers.CharField(write_only=True)
    class Meta:
        model=User
        fields=['email','first_name','last_name','username','password','password_confirm']
        
        
    def validate(self,attrs):
        if attrs['password']!=attrs['password_confirm']:
            raise serializers.ValidationError("Passwords do not match")
        return attrs
    
    def create(self,validated_data):
        validated_data.pop('password_confirm')
        user=User.objects.create_user(**validated_data)
        UserProfile.objects.create(user=user)
        return user
        
        
        