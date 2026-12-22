# Together — Emotion Support Community

A modern Django web application for supportive community conversations. It includes a landing page, account registration and login, a member dashboard, community chat rooms, real-time messaging with Django Channels/WebSockets, and a self-care resources page.

## Features
- Responsive, modern interface with gradient hero backgrounds and accessible contrast
- User registration, login and logout
- Member dashboard and community rooms
- Real-time room messaging with WebSockets
- Recent message history stored in SQLite
- Helpful emotional-wellness resource cards
- Django admin for managing rooms, messages and resources

## Run on Windows
Use Python 3.8–3.11.

```cmd
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_rooms
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Admin
Visit http://127.0.0.1:8000/admin/ and sign in with the superuser created above.

## Important
This project is a peer-support community prototype, not a crisis service or a substitute for professional mental-health care. Do not share sensitive personal information. If someone is in immediate danger, contact local emergency services or a trusted professional.

## Tech stack
Python, Django, Django Channels, WebSockets, HTML, CSS, JavaScript and SQLite.
