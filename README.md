# Book Shore — Python Web App

A small Flask application with server-rendered templates and a SQLite database. The repository's current Python entry point defines signup and signin routes and stores account records using Flask-SQLAlchemy.

## Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML templates and static assets

## Run locally

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the web framework dependencies:

   ```bash
   python -m pip install Flask Flask-SQLAlchemy
   ```

4. Start the server:

   ```bash
   python app.py
   ```

5. Open [http://localhost:5000](http://localhost:5000).

## Important security limitation

The current signup implementation stores passwords as plain text and compares them directly during signin. This is not safe for real users or production deployment. Add password hashing (for example, Werkzeug's password-hashing helpers), session-based authentication, CSRF protection and input validation before using this application with real accounts.

## Screenshots

![Book Shore web app](https://github.com/PRIYANSHUSINGH2003/Book-shore-website_Python/assets/102310770/c23144d1-eba1-4863-a97b-32e31800367a)

The previous PythonAnywhere demo URL may no longer be active; verify hosting before sharing it.
