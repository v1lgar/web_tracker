from django.test import TestCase, Client
from django.urls import reverse
from .models import User, Habit, Completion
from datetime import date

class HabitTrackerTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(email='test@example.com', password='password123')
        self.client.login(email='test@example.com', password='password123')

    def test_habit_creation(self):
        response = self.client.post(reverse('habit-create'), {'name': 'Drink Water', 'description': '2L daily'})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Habit.objects.count(), 1)
        self.assertEqual(Habit.objects.first().name, 'Drink Water')

    def test_toggle_completion(self):
        habit = Habit.objects.create(user=self.user, name='Read Book')
        response = self.client.get(reverse('toggle-completion', args=[habit.id, 'done']))
        self.assertEqual(response.status_code, 302)
        completion = Completion.objects.get(habit=habit, date=date.today())
        self.assertEqual(completion.status, 'done')

    def test_statistics_view(self):
        response = self.client.get(reverse('statistics'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'dynamicsChart')
