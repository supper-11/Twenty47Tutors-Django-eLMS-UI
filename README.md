
# Twenty47Tutors — Django eLMS (High School + Parents) — Tailored UI

Modern, student-friendly UI with:
- Cards, charts, and gradients
- Parent monitoring (attendance, logins, speed tests, suggestions)
- Email & SMS notifications
- Live classes + 1-on-1 requests

## Quick Start
```
cd twenty47tutors_django_ui
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```
Routes:
- /dashboard/
- /parents/dashboard/
- /courses/
- /sessions/
- /speedtests/

## Notifications
Set `.env` or environment vars for SMTP and Twilio/Clickatell (see project settings).
