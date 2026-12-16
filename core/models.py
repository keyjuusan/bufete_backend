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
