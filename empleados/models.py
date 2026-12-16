from django.db import models

from core.models import ModeloBase


class Empleado(ModeloBase):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    documento_identidad = models.CharField(max_length=20, unique=True)
    cargo = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True)
    fecha_ingreso = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.cargo})"
