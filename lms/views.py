from rest_framework import viewsets
from .models import padhai_course, modulo, leccion, prashna, prashna_q, chayan, bharti, pragati
from .serializers import (
    CourseSerializer, ModuleSerializer, LessonSerializer, QuizSerializer,
    QuestionSerializer, ChoiceSerializer, EnrollmentSerializer, ProgressSerializer,
)

class CourseViewSet(viewsets.ModelViewSet):
    queryset = padhai_course.objects.all()
    serializer_class = CourseSerializer

class ModuleViewSet(viewsets.ModelViewSet):
    queryset = modulo.objects.all()
    serializer_class = ModuleSerializer

class LessonViewSet(viewsets.ModelViewSet):
    queryset = leccion.objects.all()
    serializer_class = LessonSerializer

class QuizViewSet(viewsets.ModelViewSet):
    queryset = prashna.objects.all()
    serializer_class = QuizSerializer

class QuestionViewSet(viewsets.ModelViewSet):
    queryset = prashna_q.objects.all()
    serializer_class = QuestionSerializer

class ChoiceViewSet(viewsets.ModelViewSet):
    queryset = chayan.objects.all()
    serializer_class = ChoiceSerializer

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = bharti.objects.all()
    serializer_class = EnrollmentSerializer

class ProgressViewSet(viewsets.ModelViewSet):
    queryset = pragati.objects.all()
    serializer_class = ProgressSerializer
