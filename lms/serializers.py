from rest_framework import serializers
from .models import padhai_course, modulo, leccion, prashna, prashna_q, chayan, bharti, pragati

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = padhai_course
        fields = '__all__'

class ModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = modulo
        fields = '__all__'

class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = leccion
        fields = '__all__'

class QuizSerializer(serializers.ModelSerializer):
    class Meta:
        model = prashna
        fields = '__all__'

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = prashna_q
        fields = '__all__'

class ChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = chayan
        fields = '__all__'

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = bharti
        fields = '__all__'

class ProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = pragati
        fields = '__all__'
