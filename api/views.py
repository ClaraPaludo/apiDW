
# Create your views here.
from rest_framework import viewsets
from .models import Estudante, Curso, Matricula
from .serializers import EstudanteSerializer, CursoSerializer, MatriculaSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.decorators import action
from rest_framework.response import Response

class MatriculaViewSet(viewsets.ModelViewSet):
    queryset = Matricula.objects.all()
    serializer_class = MatriculaSerializer

    @action(detail=False, url_path='por-estudante/(?P<id>[^/.]+)')
    def por_estudante(self, request, id=None):
        matriculas = Matricula.objects.filter(estudante_id=id)
        serializer = self.get_serializer(matriculas, many=True)
        return Response(serializer.data)

    @action(detail=False, url_path='por-curso/(?P<id>[^/.]+)')
    def por_curso(self, request, id=None):
        matriculas = Matricula.objects.filter(curso_id=id)
        serializer = self.get_serializer(matriculas, many=True)
        return Response(serializer.data)

class EstudanteViewSet(viewsets.ModelViewSet):
    queryset = Estudante.objects.all()
    serializer_class = EstudanteSerializer


class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer


class MatriculaViewSet(viewsets.ModelViewSet):
    queryset = Matricula.objects.all()
    serializer_class = MatriculaSerializer
    
class EstudanteViewSet(viewsets.ModelViewSet):
    queryset = Estudante.objects.all()
    serializer_class = EstudanteSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['nome', 'email']
    
class EstudanteViewSet(viewsets.ModelViewSet):
    queryset = Estudante.objects.all()
    serializer_class = EstudanteSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]