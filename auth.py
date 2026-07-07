from flask import render_template, request, redirect, session
from database import get_connection


def register_routes(app):

    @app.route("/login", methods=["GET", "POST"])
    def login():

        if request.method == "POST":

            email = request.form["email"]
            password = request.form["password"]

            connection = get_connection()
            curr = connection.cursor()

            curr.execute(
                "SELECT * FROM users WHERE email = ?",
                (email,)
            )

            user = curr.fetchone()

            connection.close()

            if user is None:
                return render_template(
                    "auth/login.html",
                    error="Invalid Email"
                )

            if password != user["password"]:
                return render_template(
                    "auth/login.html",
                    error="Invalid Password"
                )

            if user["blacklisted"] == 1:
                return render_template(
                    "auth/login.html",
                    error="Your account has been blacklisted."
                )

            if user["role"] == "staff" and user["approved"] == 0:
                return render_template(
                    "auth/login.html",
                    error="Waiting for Admin Approval."
                )

            session["user_id"] = user["id"]
            session["role"] = user["role"]
            session["name"] = user["name"]

            if user["role"] == "admin":
                return redirect("/admin")

            elif user["role"] == "staff":
                return redirect("/staff")

            else:
                return redirect("/user")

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
                (name,email,password,role,approved)
                VALUES (?,?,?,?,?)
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


    @app.route("/logout")
    def logout():
        session.clear()
        return redirect("/login")