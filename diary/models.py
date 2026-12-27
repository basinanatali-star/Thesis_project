from django.db import models
from django.contrib.auth.models import User


class DiaryEntry(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class EmotionEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    situation = models.TextField(verbose_name='Ситуация')
    emotion = models.CharField(max_length=200, verbose_name='Эмоция')
    thought = models.TextField(verbose_name='Мысль')
    action = models.TextField(verbose_name='Действие')
    result = models.TextField(verbose_name='Результат')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.emotion


class ThoughtEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField(verbose_name='Мои мысли')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Мысли пользователя {self.user}'


class PlanEntry(models.Model):
    PERIOD_CHOICES = [
        ('day', 'День'),
        ('week', 'Неделя'),
        ('month', 'Месяц'),
        ('year', 'Год'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    period = models.CharField(
        max_length=10,
        choices=PERIOD_CHOICES,
        verbose_name='Период'
    )
    content = models.TextField(verbose_name='Мой план')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.get_period_display()
