from rest_framework import serializers
from .models import Producto

class ProductoSerializer(serializers.ModelSerializer):
    tipo_display = serializers.CharField(source='get_tipo_display', read_only=True)
    talla_display = serializers.CharField(source='get_talla_display', read_only=True)
    class Meta:
        model = Producto
        fields = '__all__'
        