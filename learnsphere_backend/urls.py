"""
URL configuration for learnsphere_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from lms import views as lms_views

router = routers.DefaultRouter()
router.register(r'courses', lms_views.CourseViewSet)
router.register(r'modules', lms_views.ModuleViewSet)
router.register(r'lessons', lms_views.LessonViewSet)
router.register(r'quizzes', lms_views.QuizViewSet)
router.register(r'questions', lms_views.QuestionViewSet)
router.register(r'choices', lms_views.ChoiceViewSet)
router.register(r'enrollments', lms_views.EnrollmentViewSet)
router.register(r'progresses', lms_views.ProgressViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
