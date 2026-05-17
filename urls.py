from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('cadastro/', views.cadastro, name='cadastro'),
    path('login/', views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'), # Adiciona esta linha!
    path('dashboard/', views.dashboard, name='dashboard'),
    path('lembretes/', views.lista_lembretes, name='lista_lembretes'),
    path('lembretes/novo/', views.criar_lembrete, name='criar_lembrete'),
    path('lembretes/editar/<int:id>/', views.editar_lembrete, name='editar_lembrete'),
    path('lembretes/apagar/<int:id>/', views.apagar_lembrete, name='apagar_lembrete'),
]