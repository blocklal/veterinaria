from django.db import models
from django.conf import settings

# Create your models here.


from django.db import models
from django.conf import settings

class Turno(models.Model):

    cliente = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="turnos_solicitados"
    )

    veterinario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="turnos_asignados"
    )

    fecha = models.DateTimeField()

    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('aceptado', 'Aceptado'),
        ('rechazado', 'Rechazado'),
        ('cancelado', 'Cancelado'),
    ]

    mascota = models.ForeignKey(
    'mascotas.Mascota',
    on_delete=models.CASCADE,
    related_name='turnos',
    null=True,
    blank=True,
)

    estado = models.CharField(max_length=10, choices=ESTADOS, default='pendiente')

    motivo = models.TextField(blank=True)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    

    def __str__(self):
        return f"{self.cliente} - {self.fecha.strftime('%d/%m/%Y %H:%M')} ({self.estado})"
