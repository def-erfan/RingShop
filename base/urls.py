from django.urls import path
from rest_framework import routers
from .views import RingViewSet, MaterialViewSet


router = routers.DefaultRouter()
router.register(r'api/materials', MaterialViewSet, basename='materials')
router.register(r'api/rings', RingViewSet, basename='rings')

urlpatterns = [
    
]

urlpatterns += router.urls
