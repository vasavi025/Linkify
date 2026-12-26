# Django URL Shortener

A full-stack, production-ready URL shortener web application built with **Django 5**, **PostgreSQL**, and **Bootstrap 5**. Users can register, log in, shorten long URLs into unique 6-character short codes, track clicks per link, and manage (view/delete) their own links from a personal dashboard.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Tech Stack](#tech-stack)
4. [Folder Structure](#folder-structure)
5. [Installation](#installation)
6. [Screenshots](#screenshots)
7. [Future Improvements](#future-improvements)
8. [License](#license)

---

## Project Overview

Django URL Shortener is a SaaS-style web app that lets authenticated users convert long URLs into short, shareable links (e.g. `http://localhost:8000/Ab12Xy`). Every visit to a short link is tracked and redirected to the original destination. Users can only manage links they own, and all sensitive configuration (secret key, database credentials) is loaded from environment variables — nothing is hardcoded.

## Features

- **Landing page** with hero section, feature highlights, and navigation.
- **Authentication**: register, login, logout (Django's built-in auth system, hashed passwords).
- **Dashboard**: welcome message, total URL/click stat cards, and a table of the user's links.
- **URL shortening**: generates a random unique 6-character short code per link.
- **Redirect + click tracking**: visiting a short link increments its click counter and redirects to the original URL.
- **Delete URLs**: only the owner of a link can delete it.
- **Copy-to-clipboard** button for quickly sharing a short link.
- **Django Admin panel**: manage all shortened URLs with search, filters, and ordering.
- **Validation**: URL format validation, empty-submission prevention, custom 404 page.
- **Responsive Bootstrap 5 UI** styled to look like a modern SaaS product.

## Tech Stack

**Backend:** Python 3.12+, Django 5.x, PostgreSQL, Django ORM
**Frontend:** HTML5, CSS3, Bootstrap 5, Vanilla JavaScript
**Auth:** Django's built-in authentication system
**Config:** python-decouple (`.env` based settings)
**Static files:** WhiteNoise

## Folder Structure

```
django-url-shortener/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
├── config/                 # Project settings, root URLs, WSGI/ASGI
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── accounts/                # Registration, login, logout
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
├── shortener/                # Core URL-shortening logic
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── utils.py
│   └── migrations/
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── navbar.html
│   ├── footer.html
│   ├── messages.html
│   ├── 404.html
│   ├── registration/
│   │   ├── login.html
│   │   └── register.html
│   └── shortener/
│       ├── dashboard.html
│       └── create_url.html
├── static/
│   ├── css/style.css
│   └── js/script.js
└── media/
```

## Installation

### 1. Clone / unzip the project and enter the folder

```bash
cd django-url-shortener
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

macOS / Linux:
```bash
source venv/bin/activate
```

Windows:
```bash
venv\Scripts\activate
```

### 4. Install requirements

```bash
pip install -r requirements.txt
```

### 5. Create a PostgreSQL database

Log into `psql` (or use pgAdmin) and run:

```sql
CREATE DATABASE url_shortener_db;
CREATE USER url_shortener_user WITH PASSWORD 'your_password';
ALTER ROLE url_shortener_user SET client_encoding TO 'utf8';
ALTER ROLE url_shortener_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE url_shortener_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE url_shortener_db TO url_shortener_user;
```

### 6. Configure environment variables

Copy the example file and fill in your own values:

```bash
cp .env.example .env
```

Edit `.env`:

```
SECRET_KEY=your-own-random-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DB_NAME=url_shortener_db
DB_USER=url_shortener_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
SITE_BASE_URL=http://localhost:8000
```

### 7. Run migrations

```bash
python manage.py migrate
```

### 8. Create a superuser (for the admin panel)

```bash
python manage.py createsuperuser
```

### 9. Run the development server

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** in your browser. The admin panel is available at **http://127.0.0.1:8000/admin/**.

---

## Screenshots

> _Add screenshots of the home page, dashboard, and admin panel here._

- `screenshots/home.png`
- `screenshots/dashboard.png`
- `screenshots/admin.png`

## Future Improvements

- Custom/branded short codes (user-chosen aliases)
- QR code generation for each short link
- Click analytics (charts, geographic/referrer breakdown)
- Link expiration dates
- REST API (Django REST Framework) for programmatic access
- Rate limiting to prevent abuse
- Dark mode toggle

## License

This project is provided as-is for educational and personal use.
