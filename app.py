from apps import create_app, login_manager
from apps.models import User
from flask import render_template, request, redirect, url_for

app = create_app()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# 1. LOGIN GATEWAY (Meenakshi's Backend Logic)
@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "1234":
            return redirect(url_for("dashboard_page"))
        else:
            error = "Invalid Username or Password"

    return render_template("login.html", error=error)

# 2. YOUR PURPLE DASHBOARD PANEL
@app.route("/dashboard")
def dashboard_page():
    return render_template("dashboard.html")

if __name__ == '__main__':
    app.run(debug=True)