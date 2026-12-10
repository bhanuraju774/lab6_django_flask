from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/hello/<name>")
def hello(name):
    return render_template("hello.html", name=name)


@app.route("/greet", methods=["POST"])
def greet():
    name = request.form.get("name", "").strip()
    if not name:
        return render_template("index.html", error="Please enter your name.")
    return render_template("hello.html", name=name)


if __name__ == "__main__":
    app.run(debug=True)
