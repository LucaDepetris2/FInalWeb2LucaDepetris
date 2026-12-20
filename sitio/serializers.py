from rest_framework import serializers

from .models import Consulta


class ConsultaSerializer(serializers.ModelSerializer):
    # Agrega el nombre legible de la categoría (por ejemplo "Consulta Comercial")
    categoria_nombre = serializers.CharField(source='get_categoria_display', read_only=True)

    class Meta:
        model = Consulta
        fields = ['id', 'nombre', 'email', 'telefono', 'mensaje', 'categoria', 'categoria_nombre', 'fecha']
