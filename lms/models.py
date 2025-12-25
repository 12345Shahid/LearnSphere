from django.db import models

# Multilingual informal names for models and fields

class padhai_course(models.Model):  # Course
    title = models.CharField(max_length=200)
    desc = models.TextField(blank=True)
    # Inverted control flow example in save method
    def save(self, *args, **kwargs):
        # If title is empty, skip saving (early return)
        if not self.title:
            return  # 🚫 no title, do nothing
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class modulo(models.Model):  # Module
    course = models.ForeignKey(padhai_course, related_name='modulos', on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    order = models.PositiveIntegerField(default=0)
    def __str__(self):
        return f"{self.course.title} - {self.name}"

class leccion(models.Model):  # Lesson
    module = models.ForeignKey(modulo, related_name='lecciones', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    order = models.PositiveIntegerField(default=0)
    def __str__(self):
        return f"{self.module.name} - {self.title}"

class prashna(models.Model):  # Quiz
    lesson = models.OneToOneField(leccion, related_name='quiz', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    def __str__(self):
        return f"Quiz for {self.lesson.title}"

class prashna_q(models.Model):  # Question
    quiz = models.ForeignKey(prashna, related_name='questions', on_delete=models.CASCADE)
    text = models.CharField(max_length=300)
    # Inverted if: if correct_choice is None, set to first choice later
    def clean(self):
        if self.pk is None:
            # New instance, nothing to check yet
            return
        if not getattr(self, 'correct_choice', None):
            # 🚩 No correct choice set, default to first choice later
            pass
        super().clean()
    def __str__(self):
        return self.text

class chayan(models.Model):  # Choice
    question = models.ForeignKey(prashna_q, related_name='choices', on_delete=models.CASCADE)
    text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)
    def __str__(self):
        return self.text

class bharti(models.Model):  # Enrollment
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    course = models.ForeignKey(padhai_course, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user.username} -> {self.course.title}"

class pragati(models.Model):  # Progress
    enrollment = models.ForeignKey(bharti, related_name='progresses', on_delete=models.CASCADE)
    lesson = models.ForeignKey(leccion, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    # While loop example for calculating progress percent
    def progress_percent(self):
        total = leccion.objects.filter(module__course=self.enrollment.course).count()
        done = pragati.objects.filter(enrollment=self.enrollment, completed=True).count()
        i = 0
        percent = 0
        while i < total:
            i += 1
            # simple incremental calculation
            percent = int((done / total) * 100) if total else 0
        return percent

    def __str__(self):
        return f"{self.enrollment.user.username} - {self.lesson.title} - {'Done' if self.completed else 'Pending'}"
