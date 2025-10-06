from flask import Flask, render_template, request, redirect, url_for, session
import json
import os

app = Flask(__name__)
app.secret_key = "secret_key_for_session"

USERNAME = "ZTE_suppOA"
PASSWORD = "54321"
JSON_FILE = "all_interfaces.json"

# Charger le fichier JSON
with open(JSON_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

# LOGIN
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username == USERNAME and password == PASSWORD:
            session["logged_in"] = True
            return redirect(url_for("search"))
        else:
            return render_template("login.html", error="Nom d'utilisateur ou mot de passe incorrect")
    return render_template("login.html")

# SEARCH
@app.route("/search", methods=["GET", "POST"])
def search():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    results = {}
    query = ""
    if request.method == "POST":
        query = request.form.get("site", "").strip()
        for router, interfaces in data.items():
            matched = [i for i in interfaces if query.lower() in i["description"].lower()]
            if matched:
                results[router] = matched

    return render_template("search.html", results=results, query=query)

# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# Pour Render : host 0.0.0.0 et port dynamique
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
