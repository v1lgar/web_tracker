from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from habits.models import User, Habit, Completion
from datetime import date

class Command(BaseCommand):
    help = 'Send reminders to users who have not marked their habits today'

    def handle(self, *args, **kwargs):
        users = User.objects.all()
        for user in users:
            habits = Habit.objects.filter(user=user)
            if not habits.exists():
                continue

            # Check if any habit is not marked today
            unmarked_habits = []
            for habit in habits:
                if not Completion.objects.filter(habit=habit, date=date.today()).exists():
                    unmarked_habits.append(habit.name)

            if unmarked_habits:
                self.stdout.write(f"Sending reminder to {user.email}")
                send_mail(
                    'Habit Reminder',
                    f"Hi! Don't forget to mark your habits today: {', '.join(unmarked_habits)}",
                    'noreply@habittracker.com',
                    [user.email],
                    fail_silently=False,
                )
