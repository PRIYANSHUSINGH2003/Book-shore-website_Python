import os
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL",
    "sqlite:///signup.db",
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Signup(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email_Id = db.Column(db.String(300), unique=True, nullable=False)
    # Password hashes are longer than plain-text passwords.
    password = db.Column(db.String(255), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"{self.sno} - {self.name}"


def verify_and_upgrade_password(user: Signup, supplied_password: str) -> bool:
    """Verify a password and transparently upgrade legacy plain-text records."""
    stored = user.password or ""

    if stored.startswith(("scrypt:", "pbkdf2:")):
        return check_password_hash(stored, supplied_password)

    # Compatibility for an existing local database created by the old demo.
    # On a successful legacy login, immediately replace the stored value with
    # a Werkzeug password hash.
    if stored == supplied_password:
        user.password = generate_password_hash(supplied_password)
        db.session.commit()
        return True

    return False


@app.route("/", methods=["GET", "POST"])
@app.route("/signin", methods=["GET", "POST"])
def main_page():
    login_status = None

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = Signup.query.filter_by(email_Id=email).first()
        if user and verify_and_upgrade_password(user, password):
            login_status = "Login successful"
        else:
            login_status = "Login failed"

    return render_template("index.html", login_status=login_status)


@app.route("/signup", methods=["GET", "POST"])
def sign_up_page():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email_id = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email_id or not password:
            return "Name, email and password are required.", 400

        existing_user = Signup.query.filter_by(email_Id=email_id).first()
        if existing_user:
            return "User with this email already exists.", 409

        signup = Signup(
            name=name,
            email_Id=email_id,
            password=generate_password_hash(password),
        )
        db.session.add(signup)
        db.session.commit()
        return redirect(url_for("main_page"))

    return render_template("signup.html")


# Create the local tables on first run. For production, use migrations instead.
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    # Debug mode should remain disabled outside local development.
    app.run(debug=os.getenv("FLASK_DEBUG", "0") == "1", port=5000)
