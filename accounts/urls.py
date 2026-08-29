from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import LogoutView, TestView, SignUp

urlpatterns = [
    path('api/signup/', SignUp.as_view(), name='signup'),
    path('api/login/', TokenObtainPairView.as_view(), name='login'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='new_access_token'),
    path('api/logout/', LogoutView.as_view(), name='logout'),
    
    path('api/test/', TestView.as_view(), name='test')
]