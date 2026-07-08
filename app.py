from flask import Flask, render_template, request, redirect, url_for
from config import Config
from models import db

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)


@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        # Temporary Login
        if username == "admin" and password == "1234":
            return redirect(url_for("dashboard"))

        else:
            return render_template(
                "login.html",
                error="Invalid Username or Password"
            )

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)