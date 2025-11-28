from django.urls import path
from . import views

urlpatterns = [
    path("duenos/", views.duenos, name="lista_duenos"),
    path('duenos/<int:dueno_id>/mascotas/', views.mascotas_del_dueno, name='mascotas_del_dueno'),
    path('mascota/<int:mascota_id>/turnos/', views.turnos_de_mascota, name='turnos_de_mascota'),
]
