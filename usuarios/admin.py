from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from usuarios.models import Usuario

# Register your models here.
@admin.register(Usuario)
class CustomUserAdmin(UserAdmin):
    fieldsets = (UserAdmin.fieldsets or ()) + (
        ("Vinculación laboral", {"fields": ("empleado",)}),
    )
    add_fieldsets = (UserAdmin.add_fieldsets or ()) + (
        ("Vinculación laboral", {"fields": ("empleado",)}),
    )
