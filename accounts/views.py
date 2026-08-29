from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError, ExpiredTokenError
from django.db import IntegrityError
from .models import User

# Create your views here.
class LogoutView(APIView):
    def post(self, request):
        refresh_token = request.data.get('refresh')
            
        if not refresh_token:
                return Response(
                    {"detail": "Refresh token is required."},
                    status=status.HTTP_400_BAD_REQUEST
                    )
        
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
        except TokenError:
            return Response(
                {"detail": "Success."},
                status=status.HTTP_200_OK
                )
        except ExpiredTokenError:
            return Response(
                {"detail": "Invalid refresh token."},
                status=status.HTTP_400_BAD_REQUEST
                )
        except:
            return Response(
                {"detail": "Unknown error."},
                status=status.HTTP_400_BAD_REQUEST
                )
        
        return Response(
                {"detail": "Successfully logged out."},
                status=status.HTTP_200_OK
            )


class SignUp(APIView):
    def post(self, request):
        username = request.data.get('username')
        email = request.data.get('email')
        password1 = request.data.get('password1')
        password2 = request.data.get('password2')
        
        if username is None:
            return Response({'detail': 'Username is required'},
                             status=status.HTTP_400_BAD_REQUEST)
        
        elif email is None:
            return Response({'detail': 'Email is required'},
                            status=status.HTTP_400_BAD_REQUEST)
        
        elif password1 is None or password2 is None:
            return Response({'detail': 'Both password fields are required'},
                            status=status.HTTP_400_BAD_REQUEST)
        
        elif password1 != password2:
            return Response({'detail': 'Both passwords should be the same'},
                            status=status.HTTP_400_BAD_REQUEST)
        
        try:
            user = User.objects.create(
                username=username,
                email=email,
                password=password1
            )
            user.save()
        
        except IntegrityError:
            return Response(
                {"detail": "A user with this email already exists."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        data = {
            'username': username,
            'email': email,
            'password1': password1,
            'password2': password2
        }
        return Response(data)


class TestView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response({'username': f'{request.user.username}'})