from flask import Flask, redirect, session
from database import initialize_database, create_default_admin
from auth import register_routes

app = Flask(__name__)

app.secret_key = "trekking_management_secret_key"

register_routes(app)


@app.route("/")
def home():
    return redirect("/login")


@app.route("/admin")
def admin_dashboard():

    if "user_id" not in session:
        return redirect("/login")

    if session["role"] != "admin":
        return "Access Denied"

    return "<h2>Admin Dashboard</h2>"


@app.route("/staff")
def staff_dashboard():

    if "user_id" not in session:
        return redirect("/login")

    if session["role"] != "staff":
        return "Access Denied"

    return "<h2>Staff Dashboard</h2>"


@app.route("/user")
def user_dashboard():

    if "user_id" not in session:
        return redirect("/login")

    if session["role"] != "user":
        return "Access Denied"

    return "<h2>User Dashboard</h2>"


if __name__ == "__main__":
    initialize_database()
    create_default_admin()
    app.run(debug=True, use_reloader=False)