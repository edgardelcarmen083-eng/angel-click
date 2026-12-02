
import os
import hmac
from flask import Flask, request, session, redirect, send_from_directory

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY", "")

PASSWORD = os.environ.get("ANGEL_PASSWORD", "")

@app.route("/", methods=["GET"])
def home():
    if not session.get("logged_in"):
        return redirect("/login")
    return send_from_directory(".", "index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        password = request.form.get("password", "")
        if PASSWORD and hmac.compare_digest(password, PASSWORD):
            session["logged_in"] = True
            return redirect("/")
        return "Contraseña incorrecta", 401

    return """
    <html lang="es">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <body style="background:#0b0b16;color:white;font-family:Arial;text-align:center;padding:40px">
    <h1>👼 ANGEL CLICK</h1>
    <h3>Acceso privado</h3>
    <form method="POST">
    <input name="password" type="password" placeholder="Tu contraseña" required>
    <button type="submit">ENTRAR</button>
    </form>
    </body>
    </html>
    """

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
