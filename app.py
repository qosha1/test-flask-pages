from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    name = request.form.get("name", "").strip() if request.method == "POST" else ""
    return render_template("contact.html", name=name)


CLIENTS = []


@app.route("/clients")
def clients():
    return render_template("clients.html")


@app.route("/api/clients", methods=["GET", "POST"])
def api_clients():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        name = (data.get("name") or "").strip()
        if not name:
            return jsonify(error="name required"), 400
        CLIENTS.append({"name": name})
    return jsonify(clients=CLIENTS)
