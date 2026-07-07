from flask import render_template

def register_routes(app):

    @app.route("/login")
    def login():
        return render_template("auth/login.html")


    @app.route("/register")
    def register():
        return render_template("auth/register.html")