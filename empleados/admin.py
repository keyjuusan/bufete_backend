from django.contrib import admin

from .models import Empleado


@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ("primer_nombre", "primer_apellido", "rut","cargo")
    # search_fields = ('primer_nombre', 'primer_apellido', 'rut')
    search_fields = (
        "persona__primer_nombre",
        "persona__primer_apellido",
        "persona__rut",
    )

    def get_queryset(self, request):
        return (
            super()
            .get_queryset(request)
            .select_related("persona", "usuario")
            .prefetch_related("usuario__groups")
        )

    @admin.display(description="Primer nombre", ordering="persona__primer_nombre")
    def primer_nombre(self, obj):
        return obj.persona.primer_nombre

    @admin.display(description="Primer apellido", ordering="persona__primer_apellido")
    def primer_apellido(self, obj):
        return obj.persona.primer_apellido

    @admin.display(description="RUT", ordering="persona__rut")
    def rut(self, obj):
        return obj.persona.rut or "-"

    @admin.display(description="Cargo")
    def cargo(self, obj):
        usuario = getattr(obj, "usuario", None)
        return (
            ", ".join(usuario.groups.values_list("name", flat=True)) if usuario else "-"
        )
