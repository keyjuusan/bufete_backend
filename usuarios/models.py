from django.contrib.auth.models import AbstractUser
from django.db.models import SET_NULL, OneToOneField

# Create your models here.
class Usuario(AbstractUser):
  empleado = OneToOneField(
    "empleados.Empleado",
    on_delete=SET_NULL,
    null=True,
    blank=True,
    related_name="usuario"
  )