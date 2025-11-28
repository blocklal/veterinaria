from django.urls import path
from . import views

urlpatterns = [
    path("panel/", views.panel_veterinario, name="panel_veterinario"),
    path("aceptar/<int:turno_id>/", views.aceptar_turno, name="aceptar_turno"),
    path("rechazar/<int:turno_id>/", views.rechazar_turno, name="rechazar_turno"),
    path("crear/", views.crear_turno, name="crear_turno"),
    path("mis-turnos/", views.mis_turnos, name="mis_turnos"),
]
