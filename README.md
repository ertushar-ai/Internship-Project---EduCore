# EduCore — Student Management System

A simple web-based Student Management System built with **Flask** and **SQLite**. Manage student records through an admin panel with full CRUD functionality, secured behind a login page.

## Features

- Admin login with session-based authentication
- Dashboard showing total students and recent additions
- Add, view, edit, and delete student records
- Search students by name, roll number, or course

## Tech Stack

- **Backend:** Python 3, Flask
- **Database:** SQLite
- **Frontend:** HTML5, CSS3, Jinja2 Templates

## Project Structure

```
EduCore/
├── app.py              # Main Flask app (routes & logic)
├── init_db.py          # Creates database.db and seeds admin user
├── database.db         # SQLite database file
├── requirements.txt     # Python dependencies
├── static/css/         # Stylesheets
└── templates/          # HTML templates
```

## Setup & Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Initialize the database:
   ```bash
   python init_db.py
   ```

3. Run the app:
   ```bash
   python app.py
   ```

4. Open `http://127.0.0.1:5000` in your browser.

## Default Login

| Username | Password |
|---|---|
| `admin` | `admin123` |

> Demo credentials only — change before real-world use.

## Usage

1. Log in with the credentials above.
2. View the Dashboard for a quick summary.
3. Go to Students to view, search, add, edit, or delete records.
4. Logout when done.

## Notes

This project is for learning purposes. For production use, consider hashing passwords, moving the secret key to an environment variable, and adding CSRF protection.
