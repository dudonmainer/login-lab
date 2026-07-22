from flask import Flask, render_template, request


app = Flask(__name__)

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "heraktor"

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            return render_template("success.html")
        else:
            return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True)

