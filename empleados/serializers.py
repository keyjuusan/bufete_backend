from core.serializers import ModeloBaseSerializer
from empleados.models import Empleado


class EmpleadoSerializer(ModeloBaseSerializer):
  class Meta(ModeloBaseSerializer.Meta):
    model = Empleado
    fields = "__all__"