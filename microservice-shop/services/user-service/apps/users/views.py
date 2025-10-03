from django.shortcuts import render
from rest_framework import generics,status
from rest_framework.response import Response
from .models import User, UserProfile
from .serializers import UserSerializer, UserProfileSerializer, UserWithProfileSerializer, UserRegistrationSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class=UserRegistrationSerializer
    queryset=User.objects.all()
    permission_classes=[]
    
class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class=UserProfileSerializer
    permission_classes=[IsAuthenticated]
    
    def get_object(self): #получаем пользователя
        return self.request.user
    
    

class ProfileUpdateView(generics.UpdateAPIView):
    serializer_class=UserProfileSerializer
    permission_classes=[IsAuthenticated]
    
    def get_object(self): 
        profile,created=UserProfile.objects.get_or_create(user=self.request.user)
        return profile