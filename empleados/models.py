from django.db import models

from core.models import ModeloBase, Persona


class Empleado(ModeloBase):
    ESTADOS_CIVILES = [
        ("soltero", "Soltero/a"),
        ("casado", "Casado/a"),
        ("conviviente_civil", "Conviviente civil"),
        ("divorciado", "Divorciado/a"),
        ("viudo", "Viudo/a"),
        ("separado_judicialmente", "Separado/a judicialmente"),
    ]

    persona = models.OneToOneField(
        Persona, on_delete=models.PROTECT, related_name="empleado"
    )
    estado_civil = models.CharField(
        choices=ESTADOS_CIVILES, default="soltero", max_length=22
    )

    def __str__(self):
        nombre = f"{self.persona.primer_nombre} {self.persona.primer_apellido}"

        usuario = getattr(self, "usuario", None)
        cargo = (
            ", ".join(usuario.groups.values_list("name", flat=True)) if usuario else ""
        )

        return f"{nombre} ({cargo})" if cargo else nombre
