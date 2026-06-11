import time

import redis
from flask import Flask, flash, redirect, render_template, request, session, url_for

from redis_client import create_redis_client, resolve_redis_host, resolve_redis_port

app = Flask(__name__)
app.secret_key = "passwort1234"

r = create_redis_client()


def is_logged_in():
    return bool(session.get("user_id"))


def is_admin():
    return session.get("role") == "Admin"


def require_login():
    if is_logged_in():
        return None

    flash("Bitte loggen Sie sich ein, um diesen Bereich zu nutzen.", "warning")
    return redirect(url_for("login"))


def require_admin():
    login_response = require_login()
    if login_response is not None:
        return login_response

    if not is_admin():
        flash("Nur Administratoren duerfen diesen Bereich nutzen.", "danger")
        return redirect(url_for("index"))

    return None


@app.context_processor
def inject_auth_state():
    return {
        "current_user": {
            "is_authenticated": is_logged_in(),
            "is_admin": is_admin(),
            "username": session.get("username"),
            "role": session.get("role"),
        }
    }


def get_users():
    users = []
    for key in r.keys("user:*"):
        if r.type(key) == "hash":
            users.append({"id": key.split(":")[1], "name": r.hget(key, "Username")})
    return users


def validate_product_form(form_data):
    submitted_data = {}
    clean_data = {}
    errors = {}

    for key, value in form_data.items():
        cleaned = value.strip()
        submitted_data[key] = cleaned
        if cleaned != "":
            clean_data[key] = cleaned

    if not submitted_data.get("Name"):
        errors["Name"] = "Bitte geben Sie einen Produktnamen ein."

    price = submitted_data.get("Preis", "")
    if not price:
        errors["Preis"] = "Bitte geben Sie einen Preis ein."
    else:
        try:
            if float(price) < 0:
                errors["Preis"] = "Der Preis darf nicht negativ sein."
        except ValueError:
            errors["Preis"] = "Bitte geben Sie einen gueltigen Preis ein."

    stock = submitted_data.get("Lagerbestand", "")
    if stock:
        try:
            if int(stock) < 0:
                errors["Lagerbestand"] = "Der Lagerbestand darf nicht negativ sein."
        except ValueError:
            errors["Lagerbestand"] = "Bitte geben Sie eine ganze Zahl ein."

    return clean_data, submitted_data, errors


@app.route("/login", methods=["GET", "POST"])
def login():
    if is_logged_in():
        return redirect(url_for("index"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        errors = {}
        if not username:
            errors["username"] = "Bitte geben Sie Ihren Benutzernamen ein."
        if not password:
            errors["password"] = "Bitte geben Sie Ihr Passwort ein."

        if errors:
            flash("Bitte fuellen Sie die markierten Login-Felder aus.", "danger")
            return render_template("login.html", username=username, errors=errors)

        for key in r.keys("user:*"):
            if r.type(key) != "hash":
                continue

            user = r.hgetall(key)
            if user.get("Username") == username and user.get("PasswortHash") == password:
                session["user_id"] = key.split(":")[1]
                session["username"] = user.get("Username")
                session["role"] = user.get("Rolle") or "Kunde"
                flash(f"Login erfolgreich. Willkommen, {username}!", "success")
                return redirect(url_for("index"))

        flash("Login fehlgeschlagen: Benutzername oder Passwort ist falsch.", "danger")
        errors = {
            "username": "Bitte pruefen Sie den Benutzernamen.",
            "password": "Bitte pruefen Sie das Passwort.",
        }
        return render_template("login.html", username=username, errors=errors)

    return render_template("login.html", username="", errors={})


@app.errorhandler(redis.exceptions.ConnectionError)
def handle_redis_connection_error(error):
    host = resolve_redis_host()
    port = resolve_redis_port(host)
    return (
        "Redis ist nicht erreichbar. "
        f"Erwartete Verbindung zu {host}:{port}. "
        "Starte Redis oder setze REDIS_HOST/REDIS_PORT passend.",
        503,
    )


@app.route("/logout")
def logout():
    session.clear()
    flash("Erfolgreich abgemeldet.", "info")
    return redirect(url_for("login"))


@app.route("/")
def index():
    login_response = require_login()
    if login_response is not None:
        return login_response

    keys = r.keys("product:*")
    products = []
    for key in keys:
        if r.type(key) == "hash":
            product = r.hgetall(key)
            product["id"] = key.split(":")[1]
            products.append(product)

    products.sort(key=lambda item: int(item["id"]) if item["id"].isdigit() else item["id"])
    return render_template("index.html", products=products)


@app.route("/product/<product_id>")
def detail(product_id):
    login_response = require_login()
    if login_response is not None:
        return login_response

    key = f"product:{product_id}"
    product = r.hgetall(key)
    if not product:
        return "Produkt nicht gefunden", 404

    seller_name = "Unbekannt"
    seller_id = product.get("Verkaeufer_ID")
    if seller_id:
        user = r.hgetall(f"user:{seller_id}")
        if user:
            seller_name = user.get("Username", "Unbekannt")

    return render_template("detail.html", product=product, p_id=product_id, verkaeufer=seller_name)


@app.route("/add", methods=["GET", "POST"])
def add():
    access_response = require_admin()
    if access_response is not None:
        return access_response

    if request.method == "POST":
        new_id = int(time.time())
        key = f"product:{new_id}"

        clean_data, submitted_data, errors = validate_product_form(request.form.to_dict())

        if errors:
            flash("Bitte korrigieren Sie die markierten Produktfelder.", "danger")
            return render_template(
                "form.html",
                action="add",
                product=submitted_data,
                users=get_users(),
                errors=errors,
            )

        r.hset(key, mapping=clean_data)
        if "Kategorie" in clean_data:
            r.sadd(f"idx:kategorie:{clean_data['Kategorie']}", str(new_id))

        flash("Produkt erfolgreich hinzugefuegt!", "success")
        return redirect(url_for("index"))

    return render_template("form.html", action="add", product={}, users=get_users(), errors={})


@app.route("/edit/<product_id>", methods=["GET", "POST"])
def edit(product_id):
    access_response = require_admin()
    if access_response is not None:
        return access_response

    key = f"product:{product_id}"
    product = r.hgetall(key)
    if not product:
        return "Produkt nicht gefunden", 404

    if request.method == "POST":
        clean_data, submitted_data, errors = validate_product_form(request.form.to_dict())

        if errors:
            flash("Bitte korrigieren Sie die markierten Produktfelder.", "danger")
            return render_template(
                "form.html",
                action="edit",
                product=submitted_data,
                p_id=product_id,
                users=get_users(),
                errors=errors,
            )

        for key_name, value in submitted_data.items():
            if value == "":
                r.hdel(key, key_name)
            else:
                r.hset(key, key_name, clean_data[key_name])

        flash("Produkt erfolgreich aktualisiert.", "success")
        return redirect(url_for("detail", product_id=product_id))

    return render_template("form.html", action="edit", product=product, p_id=product_id, users=get_users(), errors={})


@app.route("/delete/<product_id>", methods=["POST"])
def delete(product_id):
    access_response = require_admin()
    if access_response is not None:
        return access_response

    r.delete(f"product:{product_id}")
    flash("Produkt geloescht.", "danger")
    return redirect(url_for("index"))


@app.route("/cart")
def cart():
    login_response = require_login()
    if login_response is not None:
        return login_response

    cart_key = f"cart:{session['user_id']}"
    cart_items = r.hgetall(cart_key)

    items = []
    total = 0.0
    for product_id, amount in cart_items.items():
        product = r.hgetall(f"product:{product_id}")
        if not product:
            continue

        price = float(product.get("Preis", 0))
        qty = int(amount)
        items.append(
            {
                "id": product_id,
                "name": product.get("Name", "Unbekannt"),
                "price": price,
                "amount": qty,
                "subtotal": price * qty,
            }
        )
        total += price * qty

    return render_template("cart.html", items=items, total=total)


@app.route("/cart/add/<product_id>")
def cart_add(product_id):
    login_response = require_login()
    if login_response is not None:
        return login_response

    cart_key = f"cart:{session['user_id']}"
    r.hincrby(cart_key, product_id, 1)
    flash("Produkt zum Warenkorb hinzugefuegt.", "success")
    return redirect(url_for("index"))


@app.route("/cart/remove/<product_id>")
def cart_remove(product_id):
    login_response = require_login()
    if login_response is not None:
        return login_response

    cart_key = f"cart:{session['user_id']}"
    r.hdel(cart_key, product_id)
    flash("Produkt aus dem Warenkorb entfernt.", "info")
    return redirect(url_for("cart"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
