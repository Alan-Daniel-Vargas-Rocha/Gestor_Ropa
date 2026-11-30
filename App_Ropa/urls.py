from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ProductoViewSet, chat_inventario
from .views import ProductoViewSet


router = DefaultRouter()
router.register('productos', ProductoViewSet, basename='producto')

urlpatterns = [
    path('chat/', chat_inventario, name='chat_inventario'),
] + router.urls