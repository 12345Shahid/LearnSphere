from django.contrib import admin
from .models import (
    padhai_course, modulo, leccion, prashna, prashna_q,
    chayan, bharti, pragati,
)

admin.site.register(padhai_course)
admin.site.register(modulo)
admin.site.register(leccion)
admin.site.register(prashna)
admin.site.register(prashna_q)
admin.site.register(chayan)
admin.site.register(bharti)
admin.site.register(pragati)
