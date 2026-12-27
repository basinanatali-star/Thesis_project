from django import forms
from .models import DiaryEntry


class DiaryEntryForm(forms.ModelForm):
    class Meta:
        model = DiaryEntry
        fields = ['title', 'content']


from .models import EmotionEntry, ThoughtEntry, PlanEntry


class EmotionEntryForm(forms.ModelForm):
    class Meta:
        model = EmotionEntry
        fields = ['situation', 'emotion', 'thought', 'action', 'result']


class ThoughtEntryForm(forms.ModelForm):
    class Meta:
        model = ThoughtEntry
        fields = ['content']


class PlanEntryForm(forms.ModelForm):
    class Meta:
        model = PlanEntry
        fields = ['period', 'content']