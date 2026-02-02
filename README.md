# Habit Tracker

A web-based habit tracker built with Django.

## Features
- User registration/authentication
- Create, Edit, Delete habits
- Mark habits as Done/Skipped
- Calendar visualization
- Monthly performance chart
- Responsive design with Bootstrap

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Run migrations: `python manage.py migrate`
3. Start server: `python manage.py runserver`

## Notifications
To send reminders, run:
`python manage.py send_reminders`
This can be scheduled via a cron job or using `django-celery-beat`.
