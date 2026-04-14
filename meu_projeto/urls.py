from django.contrib import admin
from django.urls import path, include # Importe o include aqui

urlpatterns = [
    path('admin/', admin.site.urls),
    path('usuarios/', include('usuarios.urls')), # Linha que conecta o app
]
