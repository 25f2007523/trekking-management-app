from flask import Flask, redirect
from database import initialize_database, create_default_admin
from auth import register_routes

app = Flask(__name__)

app.secret_key = "trekking_management_secret_key"

register_routes(app)


@app.route("/")
def home():
    return redirect("/login")


if __name__ == "__main__":
    initialize_database()
    create_default_admin()
    app.run(debug=True, use_reloader=False)