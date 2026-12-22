# Book Shore — Python Web App

A small Flask application with server-rendered templates and a SQLite database. Users can register and submit signin details through the current routes.

## Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Werkzeug password hashing
- HTML templates and static assets

## Run locally

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install Flask Flask-SQLAlchemy
python app.py
```

Open [http://localhost:5000](http://localhost:5000).

The application creates the local SQLite table on startup. The database file is local runtime data and is excluded from source control.

## Security improvements

- New signup passwords are stored as Werkzeug password hashes, not plain text.
- If an existing local database contains legacy plain-text passwords, a successful signin upgrades that account's stored password to a hash.
- Database files are ignored by Git and the previously tracked signup database has been removed from the current branch.

The old database may remain in Git history. If it contained real user accounts, treat their old passwords as exposed and ask affected users to change any reused passwords.

## Remaining limitations

This is still a learning/demo application. It does not yet create a persistent authenticated session, and it needs CSRF protection, rate limiting, account recovery and a full authorization review before use with real accounts.
