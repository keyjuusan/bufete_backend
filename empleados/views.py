from core.views import ModeloBaseViewSet
from empleados.models import Empleado
from empleados.serializers import EmpleadoSerializer


class EmpleadosViewSet(ModeloBaseViewSet):
  queryset = Empleado.objects.all()
  serializer_class = EmpleadoSerializer