from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import viewsets
from rest_framework.permissions import AllowAny,IsAuthenticated
from .permissions import IsOwner
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User
from .seralizer import RegisterSerializer,UpdateProfileSerializer,UserProfileSerializer,ChangePasswordSerializer,LoginSerializer

# Create your views here.


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if not serializer.is_valid():
            return Response({
                "message": "validation error",
                "errors": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        user = serializer.save()

        return Response({
            "message": "account created successfully",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role
            }
        }, status=status.HTTP_201_CREATED)

    
class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return Response({
                "message": "validation error",
                "errors": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        user = authenticate(username=username, password=password)

        if not user:
            return Response({
                "message": "invalid credentials"
            }, status=status.HTTP_401_UNAUTHORIZED)

        refresh = RefreshToken.for_user(user)

        return Response({
            "message": "login successful",
            "user": {
                "id": user.id,
                "username": user.username,
                "role": user.role
            },
            "tokens": {
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            }
        }, status=status.HTTP_200_OK)
        
        
class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ChangePasswordSerializer(
            data=request.data,
            context={'request': request}
        )

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response({
                "message": "refresh token required"
            }, status=400)

        serializer.save()

        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
        except Exception:
            return Response({
                "message": "invalid refresh token"
            }, status=400)

        return Response({
            "message": "Password changed successfully. Please login again."
        }, status=200)
        
        
        
class LogoutView(APIView):
    permission_classes=[IsAuthenticated]
    
    def post(self,request):
        refresh_token=request.data.get('refresh')
        
        if not refresh_token:
            return Response({'message':'refresh token required'},status=status.HTTP_400_BAD_REQUEST)
        
        try:
            token=RefreshToken(refresh_token)
            token.blacklist()
        except:
             return Response({"message": "invalid token"}, status=400)

        return Response({"message": "Logout successful"}, status=200)
    
    
    
    
class ProfileViewSets(viewsets.ViewSet):
    permission_classes=[IsAuthenticated,IsOwner]
    
    
    def retrieve(self, request, pk=None):
        user = request.user
        serializer = UserProfileSerializer(user)
        return Response(serializer.data)
    
    #def retrieve(self,request,pk=None):
       # serializer=UserProfileSerializer(request.user)
       # return Response(serializer.data)
    
    
    def update(self, request,pk=None):
        serializer = UpdateProfileSerializer(
            instance=request.user,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Profile updated",
                "data": serializer.data
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
def home(request):
    return render(request, 'base.html')
            