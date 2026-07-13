from django.shortcuts import render, get_object_or_404
from rest_framework.response import Response
from rest_framework import viewsets
from drf_spectacular.utils import extend_schema

from .serializers import RingSerializer, MaterialSerializer
from .models import Ring, Material


# Create your views here.
@extend_schema(tags=["Rings"])
class RingViewSet(viewsets.ViewSet):
    def list(self, request):
        products = Ring.objects.all()
        serializer = RingSerializer(products, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        product = get_object_or_404(Ring, id=pk)
        serializer = RingSerializer(product)
        return Response(serializer.data)
    
    
@extend_schema(tags=["Materials"])
class MaterialViewSet(viewsets.ViewSet):
    def list(self, request):
        materials = Material.objects.all()
        serializer = MaterialSerializer(materials, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        material = get_object_or_404(Material, id=pk)
        serializer = MaterialSerializer(material)
        return Response(serializer.data)