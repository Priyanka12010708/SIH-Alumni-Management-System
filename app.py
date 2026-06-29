from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/alumni")
def alumni():
    return render_template("alumni.html")

@app.route("/events")
def events():
    return render_template("events.html")
@app.route("/student")
def student():
    return render_template("student.html")
if __name__ == "__main__":
    app.run(debug=True)