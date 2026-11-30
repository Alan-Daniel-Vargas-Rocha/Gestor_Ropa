from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import HttpResponse
import openpyxl
from .models import Producto
from .serializers import ProductoSerializer
from .notificaciones import enviar_alerta_inventario
from .ia_helper import consultar_inventario_con_ia

# 1. Clase para manejar la API de productos
class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    search_fields = ['nombre', 'color']

    def perform_create(self, serializer):
        serializer.save()
        if Producto.objects.count() == 10:
            print("¡Llegó a 10! Enviando alerta...")
            enviar_alerta_inventario()

    # Acción personalizada para exportar los productos a un archivo Excel
    @action(detail=False, methods=['get'], url_path='export')
    def export(self, request):
        qs = self.filter_queryset(self.get_queryset())
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Catalogo"
        ws.append(['ID', 'Nombre', 'Tipo', 'Talla', 'Color', 'Precio', 'Cantidad', 'Imagen'])
        
        for p in qs.iterator():
            ws.append([
                p.id, p.nombre, p.get_tipo_display(), p.get_talla_display(), 
                p.color, float(p.precio), p.cantidad, p.imagen or ''
            ])
        
        # Crear la respuesta HTTP con el archivo Excel
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = 'attachment; filename="catalogo.xlsx"'
        wb.save(response)
        return response

# 2. Endpoint para el chat con la IA (AFUERA DE LA CLASE)
@api_view(['POST'])
def chat_inventario(request):
    pregunta = request.data.get('pregunta', '')
    if not pregunta:
        return Response({"error": "Falta la pregunta"}, status=400)
    
    respuesta = consultar_inventario_con_ia(pregunta)
    return Response({"respuesta": respuesta})