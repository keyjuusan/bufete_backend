from rest_framework import permissions
from rest_framework.permissions import DjangoModelPermissions


class PermisosDeModeloEstrictos(DjangoModelPermissions):
    perms_map = {
        'GET': ['%(app_label)s.view_%(model_name)s'],
        'OPTIONS': [],
        'HEAD': [],
        'POST': ['%(app_label)s.add_%(model_name)s'],
        'PUT': ['%(app_label)s.change_%(model_name)s'],
        'PATCH': ['%(app_label)s.change_%(model_name)s'],
        'DELETE': ['%(app_label)s.delete_%(model_name)s'],
    }

class PerteneceAGrupo(permissions.BasePermission):
    grupos_permitidos: list[str] = []

    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        if request.user.is_superuser:
            return True
        return request.user.groups.filter(name__in=self.grupos_permitidos).exists()

class EsAdministrador(PerteneceAGrupo):
    grupos_permitidos = ['Administrador']
