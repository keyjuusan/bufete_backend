from django.contrib import admin

from .models import Empleado


@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('nombres', 'apellidos', 'documento_identidad', 'cargo')
    search_fields = ('nombres', 'apellidos', 'documento_identidad')
