
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import EmotionEntry, ThoughtEntry, PlanEntry


class DiaryTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword123'
        )

        self.client.login(
            username='testuser',
            password='testpassword123'
        )

    def test_home_page(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)

    def test_entry_list_requires_login(self):
        self.client.logout()

        response = self.client.get(reverse('entry_list'))

        self.assertEqual(response.status_code, 302)

    def test_saved_entries_page(self):
        response = self.client.get(reverse('saved_entries'))

        self.assertEqual(response.status_code, 200)

    def test_create_emotion_entry(self):
        self.client.post(
            reverse('emotion_create'),
            {
                'situation': 'Тестовая ситуация',
                'emotion': 'Радость',
                'thought': 'Тестовая мысль',
                'action': 'Тестовое действие',
                'result': 'Хороший результат',
            }
        )

        self.assertEqual(EmotionEntry.objects.count(), 1)

    def test_create_thought_entry(self):
        self.client.post(
            reverse('thought_create'),
            {
                'content': 'Моя тестовая мысль',
            }
        )

        self.assertEqual(ThoughtEntry.objects.count(), 1)

    def test_create_plan_entry(self):
        self.client.post(
            reverse('plan_create'),
            {
                'period': 'week',
                'content': 'Мой тестовый план',
            }
        )

        self.assertEqual(PlanEntry.objects.count(), 1)

    def test_edit_emotion_entry(self):
        entry = EmotionEntry.objects.create(
            user=self.user,
            situation='Старая ситуация',
            emotion='Грусть',
            thought='Старая мысль',
            action='Старое действие',
            result='Старый результат'
        )

        self.client.post(
            reverse('emotion_edit', args=[entry.pk]),
            {
                'situation': 'Новая ситуация',
                'emotion': 'Радость',
                'thought': 'Новая мысль',
                'action': 'Новое действие',
                'result': 'Новый результат',
            }
        )

        entry.refresh_from_db()

        self.assertEqual(entry.emotion, 'Радость')

    def test_edit_thought_entry(self):
        entry = ThoughtEntry.objects.create(
            user=self.user,
            content='Старая мысль'
        )

        self.client.post(
            reverse('thought_edit', args=[entry.pk]),
            {
                'content': 'Новая мысль',
            }
        )

        entry.refresh_from_db()

        self.assertEqual(entry.content, 'Новая мысль')

    def test_edit_plan_entry(self):
        entry = PlanEntry.objects.create(
            user=self.user,
            period='week',
            content='Старый план'
        )

        self.client.post(
            reverse('plan_edit', args=[entry.pk]),
            {
                'period': 'month',
                'content': 'Новый план',
            }
        )

        entry.refresh_from_db()

        self.assertEqual(entry.content, 'Новый план')

    def test_delete_emotion_entry(self):
        entry = EmotionEntry.objects.create(
            user=self.user,
            situation='Ситуация',
            emotion='Радость',
            thought='Мысль',
            action='Действие',
            result='Результат'
        )

        self.client.post(
            reverse('emotion_delete', args=[entry.pk])
        )

        self.assertEqual(EmotionEntry.objects.count(), 0)

    def test_delete_thought_entry(self):
        entry = ThoughtEntry.objects.create(
            user=self.user,
            content='Моя мысль'
        )

        self.client.post(
            reverse('thought_delete', args=[entry.pk])
        )

        self.assertEqual(ThoughtEntry.objects.count(), 0)

    def test_delete_plan_entry(self):
        entry = PlanEntry.objects.create(
            user=self.user,
            period='week',
            content='Мой план'
        )

        self.client.post(
            reverse('plan_delete', args=[entry.pk])
        )

        self.assertEqual(PlanEntry.objects.count(), 0)

    def test_user_cannot_view_another_users_emotion(self):
        another_user = User.objects.create_user(
            username='anotheruser',
            password='testpassword123'
        )

        entry = EmotionEntry.objects.create(
            user=another_user,
            situation='Чужая ситуация',
            emotion='Грусть',
            thought='Чужая мысль',
            action='Чужое действие',
            result='Чужой результат'
        )

        response = self.client.get(
            reverse('emotion_detail', args=[entry.pk])
        )

        self.assertEqual(response.status_code, 404)