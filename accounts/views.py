from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError, ExpiredTokenError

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
        
class TestView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response({'username': f'{request.user.username}'})