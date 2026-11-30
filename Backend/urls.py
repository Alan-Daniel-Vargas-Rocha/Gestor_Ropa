
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('App_Ropa.urls')),  # Agrega esta línea para incluir las URLs de la app App_Ropa
]
