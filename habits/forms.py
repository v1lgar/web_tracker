from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Habit

class UserRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('email',)

class HabitForm(forms.ModelForm):
    class Meta:
        model = Habit
        fields = ('name', 'description')
