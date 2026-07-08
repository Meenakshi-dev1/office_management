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
    return render_template("dashboard.html", show_header=True)

@app.route("/bank-master/")
def bank_master():
    return render_template("bank_master.html", show_header=False)

@app.route("/bank-master/new")
def bank_master_new():
    return render_template("bank_master_form.html", show_header=False)

@app.route("/bank-master/save", methods=["POST"])
def bank_master_save():
    bank_name = request.form.get("bank_name")

    print(bank_name)   # test

    return redirect(url_for("bank_master"))

@app.route("/customer-master")
def customer_master():
    return render_template(
        "customer_master.html",
        show_header=False
    )

@app.route("/customer-master/new")
def customer_master_new():
    return render_template("customer_master_form.html", show_header=False)

@app.route("/customer-master/save", methods=["POST"])
def customer_master_save():
    # Save code here
    return redirect(url_for("customer_master"))



if __name__ == '__main__':
    app.run(debug=True)