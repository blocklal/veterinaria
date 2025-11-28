from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Mascota(models.Model):
    ESPECIES = [
        ('perro', 'Perro'),
        ('gato', 'Gato'),
        ('conejo', 'Conejo'),
        ('ave', 'Ave'),
        ('otro', 'Otro'),
    ]

    nombre = models.CharField(max_length=100)
    edad = models.PositiveIntegerField()
    dueño = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mascotas')
    especie = models.CharField(max_length=20, choices=ESPECIES)
    raza = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.especie})"
