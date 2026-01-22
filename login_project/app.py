from flask import Flask, render_template, request

app = Flask(__name__)

# Dummy credentials
USERNAME = "admin"
PASSWORD = "1234"

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    user = request.form["username"]
    pwd = request.form["password"]

    if user == USERNAME and pwd == PASSWORD:
        return render_template("success.html", user=user)
    else:
        return "<h3>Invalid credentials. Try again!</h3>"

if __name__ == "__main__":
    app.run(debug=True)