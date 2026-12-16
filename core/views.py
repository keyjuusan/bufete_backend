from rest_framework import viewsets

from core.models import Persona
from core.serializers import PersonaSerializer
from usuarios.permissions import PermisosDeModeloEstrictos


# Create your views here.
class ModeloBaseViewSet(viewsets.ModelViewSet):
    permission_classes = [PermisosDeModeloEstrictos]

    def perform_create(self, serializer):
        serializer.save(
            creado_por=self.request.user,
            modificado_por=self.request.user
        )

    def perform_update(self, serializer):
        serializer.save(modificado_por=self.request.user)

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.modificado_por = self.request.user
        instance.save()

class PersonasViewSet(ModeloBaseViewSet):
  queryset = Persona.objects.all()
  serializer_class = PersonaSerializer