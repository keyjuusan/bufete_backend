from django.db import models

from bufete.settings.base import AUTH_USER_MODEL


# Create your models here.
class ModeloBase(models.Model):
    creado = models.DateTimeField(auto_now_add=True)
    creado_por = models.ForeignKey(
        AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="%(class)s_creados",
    )
    modificado = models.DateTimeField(auto_now_add=True)
    modificado_por = models.ForeignKey(
        AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="%(class)s_modificados",
    )

    class Meta:
      abstract = True

class Persona(ModeloBase):
  primer_nombre = models.CharField(max_length=30)
  segundo_nombre = models.CharField(max_length=30,null=True,blank=True)
  primer_apellido = models.CharField(max_length=30)
  segundo_apellido = models.CharField(max_length=30,null=True,blank=True)
  rut = models.DecimalField(null=True,blank=True,default=0,max_digits=9,decimal_places=0)  # pyright: ignore[reportArgumentType]
  direccion_domicilio = models.TextField(blank=True,null=True)
  correo = models.EmailField(null=True,blank=True)
  telefono = models.DecimalField(max_digits=9,blank=True,null=True,default=0,decimal_places=0)
  nacionalidad = models.CharField(max_length=30,null=True,blank=True,default="Chilena")