from rest_framework import serializers

from core.models import Persona

class ModeloBaseSerializer(serializers.ModelSerializer):
    creado_por_nombre = serializers.CharField(source='creado_por.username', read_only=True)
    modificado_por_nombre = serializers.CharField(source='modificado_por.username', read_only=True)

    class Meta:
        abstract = True
        read_only_fields = [
            'id',
            'creado',
            'modificado',
            'creado_por',
            'modificado_por',
        ]

class PersonaSerializer(ModeloBaseSerializer):
  class Meta(ModeloBaseSerializer.Meta):
    model = Persona
    fields = "__all__"