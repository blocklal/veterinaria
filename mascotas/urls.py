from django.urls import path
from . import views

urlpatterns = [
    path('registrar/', views.registrar_mascota, name='registrar_mascota'),
    path('mis-mascotas/', views.mis_mascotas, name='mis_mascotas'),
]
