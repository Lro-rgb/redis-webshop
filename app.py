from flask import Flask, render_template, request, redirect, url_for, flash, session
import redis
import time

from redis_client import create_redis_client, resolve_redis_host, resolve_redis_port

app = Flask(__name__)
app.secret_key = "passwort1234"

r = create_redis_client()


def get_users():
    users = []
    for k in r.keys('user:*'):
        if r.type(k) == 'hash':
            users.append({"id": k.split(':')[1], "name": r.hget(k, "Username")})
    return users


def validate_product_form(form_data):
    submitted_data = {}
    clean_data = {}
    errors = {}

    for k, v in form_data.items():
        value = v.strip()
        submitted_data[k] = value
        if value != "":
            clean_data[k] = value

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
            errors["Preis"] = "Bitte geben Sie einen gültigen Preis ein."

    stock = submitted_data.get("Lagerbestand", "")
    if stock:
        try:
            if int(stock) < 0:
                errors["Lagerbestand"] = "Der Lagerbestand darf nicht negativ sein."
        except ValueError:
            errors["Lagerbestand"] = "Bitte geben Sie eine ganze Zahl ein."

    return clean_data, submitted_data, errors

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        errors = {}
        if not username:
            errors["username"] = "Bitte geben Sie Ihren Benutzernamen ein."
        if not password:
            errors["password"] = "Bitte geben Sie Ihr Passwort ein."

        if errors:
            flash("Bitte füllen Sie die markierten Login-Felder aus.", "danger")
            return render_template('login.html', username=username, errors=errors)
        
        keys = r.keys('user:*')
        for k in keys:
            if r.type(k) == 'hash':
                user = r.hgetall(k)
                if user.get('Username') == username and user.get('PasswortHash') == password:
                    session['user_id'] = k.split(':')[1]
                    session['username'] = user.get('Username')
                    session['role'] = user.get('Rolle', 'Kunde')
                    flash(f"Login erfolgreich. Willkommen, {username}!", "success")
                    return redirect(url_for('index'))
        
        flash("Login fehlgeschlagen: Benutzername oder Passwort ist falsch.", "danger")
        errors = {
            "username": "Bitte prüfen Sie den Benutzernamen.",
            "password": "Bitte prüfen Sie das Passwort.",
        }
        return render_template('login.html', username=username, errors=errors)
    return render_template('login.html', errors={})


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

@app.route('/logout')
def logout():
    session.clear()
    flash("Erfolgreich abgemeldet.", "info")
    return redirect(url_for('login')) # Leitet nach dem Logout direkt zur Login-Seite

@app.route('/')
def index():
    if 'user_id' not in session:
        flash("Bitte loggen Sie sich ein, um diese Seite zu sehen.", "warning")
        return redirect(url_for('login'))

    keys = r.keys('product:*')
    products =[]
    for key in keys:
        if r.type(key) == 'hash':
            prod = r.hgetall(key)
            prod['id'] = key.split(':')[1]
            products.append(prod)
    
    products.sort(key=lambda x: int(x['id']) if x['id'].isdigit() else x['id'])
    return render_template('index.html', products=products)

@app.route('/product/<product_id>')
def detail(product_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    key = f"product:{product_id}"
    product = r.hgetall(key)
    if not product:
        return "Produkt nicht gefunden", 404
    
    verkaeufer_name = "Unbekannt"
    if "Verkaeufer_ID" in product:
        user = r.hgetall(f"user:{product['Verkaeufer_ID']}")
        if user:
            verkaeufer_name = user.get("Username", "Unbekannt")

    return render_template('detail.html', product=product, p_id=product_id, verkaeufer=verkaeufer_name)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if session.get('role') != 'Admin':
        flash("Nur Administratoren dürfen Produkte hinzufügen.", "danger")
        return redirect(url_for('index'))

    if request.method == 'POST':
        new_id = int(time.time())
        key = f"product:{new_id}"
        
        clean_data, submitted_data, errors = validate_product_form(request.form.to_dict())

        if errors:
            flash("Bitte korrigieren Sie die markierten Produktfelder.", "danger")
            return render_template(
                'form.html',
                action="add",
                product=submitted_data,
                users=get_users(),
                errors=errors,
            )
                
        r.hset(key, mapping=clean_data)
        
        if "Kategorie" in clean_data:
            r.sadd(f"idx:kategorie:{clean_data['Kategorie']}", str(new_id))

        flash(f"Produkt erfolgreich hinzugefügt!", "success")
        return redirect(url_for('index'))
    
    return render_template('form.html', action="add", product={}, users=get_users(), errors={})

@app.route('/edit/<product_id>', methods=['GET', 'POST'])
def edit(product_id):
    if session.get('role') != 'Admin':
        flash("Nur Administratoren dürfen Produkte bearbeiten.", "danger")
        return redirect(url_for('index'))

    key = f"product:{product_id}"
    
    if request.method == 'POST':
        clean_data, submitted_data, errors = validate_product_form(request.form.to_dict())

        if errors:
            flash("Bitte korrigieren Sie die markierten Produktfelder.", "danger")
            return render_template(
                'form.html',
                action="edit",
                product=submitted_data,
                p_id=product_id,
                users=get_users(),
                errors=errors,
            )

        for k, v in submitted_data.items():
            if v == "":
                r.hdel(key, k)
            else:
                r.hset(key, k, clean_data[k])
                
        flash("Produkt erfolgreich aktualisiert", "success")
        return redirect(url_for('detail', product_id=product_id))

    product = r.hgetall(key)

    return render_template('form.html', action="edit", product=product, p_id=product_id, users=get_users(), errors={})

@app.route('/delete/<product_id>', methods=['POST'])
def delete(product_id):
    if session.get('role') != 'Admin':
        flash("Nur Administratoren dürfen Produkte löschen.", "danger")
        return redirect(url_for('index'))

    r.delete(f"product:{product_id}")
    flash("Produkt gelöscht.", "danger")
    return redirect(url_for('index'))

@app.route('/cart')
def cart():
    if not session.get('user_id'):
        return redirect(url_for('login'))

    cart_key = f"cart:{session['user_id']}"
    cart_items = r.hgetall(cart_key)
    
    items =[]
    total = 0.0
    for p_id, amount in cart_items.items():
        prod = r.hgetall(f"product:{p_id}")
        if prod:
            price = float(prod.get('Preis', 0))
            qty = int(amount)
            items.append({
                'id': p_id,
                'name': prod.get('Name', 'Unbekannt'),
                'price': price,
                'amount': qty,
                'subtotal': price * qty
            })
            total += (price * qty)
            
    return render_template('cart.html', items=items, total=total)

@app.route('/cart/add/<product_id>')
def cart_add(product_id):
    if not session.get('user_id'):
        return redirect(url_for('login'))
        
    cart_key = f"cart:{session['user_id']}"
    r.hincrby(cart_key, product_id, 1)
    flash("Produkt zum Warenkorb hinzugefügt.", "success")
    return redirect(url_for('index'))

@app.route('/cart/remove/<product_id>')
def cart_remove(product_id):
    if not session.get('user_id'):
        return redirect(url_for('login'))
        
    cart_key = f"cart:{session['user_id']}"
    r.hdel(cart_key, product_id)
    flash("Produkt aus dem Warenkorb entfernt.", "info")
    return redirect(url_for('cart'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
