from flask import Flask
from database import initialize_database,create_default_admin


app = Flask(__name__)

app.secret_key="trekking_management_secret_key"

initialize_database()
create_default_admin()

@app.route("/")
def home():
    return "<h1>Welcome to Trekking Management Application</h1>"


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)


