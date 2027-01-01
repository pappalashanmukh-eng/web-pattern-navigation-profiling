# Web Pattern and Navigation Profiling

A small Django portfolio project that records page visits and displays basic navigation analytics.

## Features
- Demo pages: Home, About, Services, Contact
- Records page visits with session ID, page name, timestamp, and previous page
- Dashboard showing total visits, unique sessions, popular pages, and common navigation transitions
- Uses Django and SQLite for a simple local setup

## Run locally
1. Install Python 3.10+.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Run migrations: `python manage.py migrate`
5. Start server: `python manage.py runserver`
6. Open `http://127.0.0.1:8000/`

## Note
This is a recreated portfolio implementation for learning and demonstration. It should not be described as the exact original academic submission unless it matches that work.
