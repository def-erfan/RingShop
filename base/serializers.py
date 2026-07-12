from rest_framework import serializers
from .models import Ring, Material, ImagePack


class ImagePackSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImagePack
        fields = ['id', 'title', 'images']
        
        
class MaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Material
        fields = ['id', 'material', 'price', 'rings']

    
class RingMaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Material
        fields = ['id', 'material', 'price']


class RingSerializer(serializers.ModelSerializer):
    material = RingMaterialSerializer()
    image_pack = ImagePackSerializer()
    class Meta:
        model = Ring
        fields = ['id',
                  'title', 'details', 'material', 'sizes', 'mass',
                  'extra_money', 'static_price',
                  'cover_image', 'image_pack']
