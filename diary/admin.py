from django.contrib import admin
from .models import EmotionEntry, ThoughtEntry, PlanEntry


admin.site.register(EmotionEntry)
admin.site.register(ThoughtEntry)
admin.site.register(PlanEntry)
