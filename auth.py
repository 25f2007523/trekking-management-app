from flask import render_template, request, redirect
from database import get_connection


def register_routes(app):

    @app.route("/login", methods=["GET", "POST"])
    def login():
        return render_template("auth/login.html")


    @app.route("/register", methods=["GET", "POST"])
    def register():

        if request.method == "POST":

            name = request.form["name"]
            email = request.form["email"]
            password = request.form["password"]
            role = request.form["role"]

            connection = get_connection()
            curr = connection.cursor()

            # We check if email already existing
            curr.execute(
                "SELECT id FROM users WHERE email = ?",
                (email,)
            )

            existing_user = curr.fetchone()

            if existing_user:
                connection.close()
                return render_template(
                    "auth/register.html",
                    error="Email already registered."
                )

            if role == "staff":
                approved = 0
            else:
                approved = 1

            curr.execute("""
                INSERT INTO users
                (name, email, password, role, approved)
                VALUES (?, ?, ?, ?, ?)
            """, (
                name,
                email,
                password,
                role,
                approved
            ))

            connection.commit()
            connection.close()

            return redirect("/login")

        return render_template("auth/register.html")