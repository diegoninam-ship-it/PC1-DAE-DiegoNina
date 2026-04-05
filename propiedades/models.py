from django.db import models
from propietarios.models import Propietario

class Propiedad(models.Model):

    TIPO_CHOICES = [
        ('casa', 'Casa'),
        ('departamento', 'Departamento'),
        ('terreno', 'Terreno'),
    ]

    direccion = models.CharField(max_length=200)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)

    propietario = models.ForeignKey(
        Propietario,
        on_delete=models.CASCADE,
        related_name='propiedades'
    )

    def __str__(self):
        return self.direccion

    class Meta:
        verbose_name_plural = "Propiedades"