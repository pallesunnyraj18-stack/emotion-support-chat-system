# Together – Emotion Support Community

A modern web-based Emotion Support Community built with Python and Django. Together provides a welcoming online space where users can connect, communicate, and access mental wellness resources.

## Features

- User registration and secure login
- Personalized user dashboard
- Real-time communication using WebSockets
- Dedicated emotional support chat rooms
- Persistent chat message storage
- Mental wellness and self-care resources
- Responsive and modern user interface
- Django administration panel

## Technology Stack

- **Frontend:** HTML, CSS
- **Backend:** Python, Django
- **Real-time Communication:** Django Channels, WebSockets
- **Database:** SQLite
- **ASGI Server:** Daphne

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/pallesunnyraj18-stack/emotion-support-chat-system.git
cd emotion-support-chat-system
```

### 2. Install dependencies

```bash
py -3.11 -m pip install -r requirements.txt
```

### 3. Apply database migrations

```bash
py -3.11 manage.py migrate
```

### 4. Load starter data

```bash
py -3.11 manage.py seed_rooms
```

### 5. Start the development server

```bash
py -3.11 manage.py runserver
```

Open your browser at:

http://127.0.0.1:8000/

## Project Structure

```text
emotion-support-chat-system/
├── chat/
├── config/
├── static/
│   └── chat/
├── templates/
│   ├── chat/
│   └── registration/
├── manage.py
├── requirements.txt
└── README.md
```
## Project Screenshots

### Home Page
![Home Page](Screenshot%202026-12-22%20190708.png)

### Login Page
![Login Page](Screenshot%202026-12-22%20190753.png)

### Dashboard
![Dashboard](Screenshot%202026-12-22%20190815.png)

### Chat Room
![Chat Room](Screenshot%202026-12-22%20190846.png)
## Project Screenshots

![Screenshot 1](Screenshot%202026-12-22%20190708.png)

![Screenshot 2](Screenshot%202026-12-22%20190753.png)

![Screenshot 3](Screenshot%202026-12-22%20190815.png)

![Screenshot 4](Screenshot%202026-12-22%20190846.png)
## Project Purpose

Together aims to provide a supportive digital community where people can communicate, share experiences, and explore helpful wellbeing resources.

**Disclaimer:** This is an educational peer-support prototype, not a substitute for professional mental health care or emergency services.

## Author

**Sunny Raj Palle**

GitHub: https://github.com/pallesunnyraj18-stack

---

⭐ If you find this project interesting, consider giving the repository a star!
