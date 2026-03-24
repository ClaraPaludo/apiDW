from rest_framework import serializers
from .models import Estudante, Curso, Matricula


class EstudanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estudante
        fields = '__all__'


class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Curso
        fields = '__all__'


class MatriculaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Matricula
        fields = '__all__'

    def validate(self, data):
        if Matricula.objects.filter(
            estudante=data['estudante'],
            curso=data['curso']
        ).exists():
            raise serializers.ValidationError("Aluno já matriculado neste curso")
        return data