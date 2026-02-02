from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Habit, Completion
from .forms import UserRegistrationForm, HabitForm
from datetime import date, timedelta
from django.db.models import Count
import json

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful.")
            return redirect('habit-list')
    else:
        form = UserRegistrationForm()
    return render(request, 'habits/register.html', {'form': form})

@login_required
def habit_list(request):
    habits = Habit.objects.filter(user=request.user)
    today = date.today()

    habit_data = []
    for habit in habits:
        completion = Completion.objects.filter(habit=habit, date=today).first()
        habit_data.append({
            'habit': habit,
            'status': completion.status if completion else None
        })

    return render(request, 'habits/habit_list.html', {'habits': habit_data, 'today': today})

@login_required
def habit_detail(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id, user=request.user)
    today = date.today()
    history = []

    # Optimize by fetching all completions for this habit in one go
    start_date = today - timedelta(days=29)
    completions = Completion.objects.filter(habit=habit, date__range=[start_date, today])
    completion_dict = {c.date: c.status for c in completions}

    for i in range(30):
        d = today - timedelta(days=i)
        history.append({
            'date': d,
            'status': completion_dict.get(d)
        })
    return render(request, 'habits/habit_detail.html', {'habit': habit, 'history': history})

@login_required
def habit_create(request):
    if request.method == 'POST':
        form = HabitForm(request.POST)
        if form.is_valid():
            habit = form.save(commit=False)
            habit.user = request.user
            habit.save()
            return redirect('habit-list')
    else:
        form = HabitForm()
    return render(request, 'habits/habit_form.html', {'form': form, 'title': 'New Habit'})

@login_required
def habit_update(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id, user=request.user)
    if request.method == 'POST':
        form = HabitForm(request.POST, instance=habit)
        if form.is_valid():
            form.save()
            return redirect('habit-list')
    else:
        form = HabitForm(instance=habit)
    return render(request, 'habits/habit_form.html', {'form': form, 'title': 'Edit Habit'})

@login_required
def toggle_completion(request, habit_id, status):
    habit = get_object_or_404(Habit, id=habit_id, user=request.user)
    today = date.today()
    completion, created = Completion.objects.get_or_create(habit=habit, date=today)
    completion.status = status
    completion.save()
    return redirect('habit-list')

@login_required
def habit_delete(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id, user=request.user)
    habit.delete()
    return redirect('habit-list')

@login_required
def statistics(request):
    today = date.today()
    start_date = today - timedelta(days=29)

    # Optimize using aggregation
    completions = Completion.objects.filter(
        habit__user=request.user,
        date__range=[start_date, today],
        status='done'
    ).values('date').annotate(count=Count('id'))

    counts_dict = {c['date']: c['count'] for c in completions}

    labels = []
    data_done = []

    for i in range(29, -1, -1):
        d = today - timedelta(days=i)
        labels.append(d.strftime('%Y-%m-%d'))
        data_done.append(counts_dict.get(d, 0))

    context = {
        'labels': json.dumps(labels),
        'data_done': json.dumps(data_done),
    }
    return render(request, 'habits/statistics.html', context)
