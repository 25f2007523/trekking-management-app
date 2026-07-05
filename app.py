from flask import Flask
from database import initialize_database


app = Flask(__name__)

app.secret_key="trekking_management_secret_key"

initialize_database()

@app.route("/")
def home():
    return "<h1>Welcome to Trekking Management Application</h1>"


if __name__ == "__main__":
    app.run(debug=True)


#from flask import Flask
#from database import initialize_database
#
#print("Step 1")
#
#app = Flask(__name__)
#print("Step 2")
#
#app.secret_key = "trekking_management_secret_key"
#
#print("Step 3")
#
#initialize_database()
#
#print("Step 4")
#
#@app.route("/")
#def home():
#    return "<h1>Welcome to Trekking Management Application</h1>"
#
#print("Step 5")
#
#if __name__ == "__main__":
#    print("Step 6")
#    app.run(debug=True)