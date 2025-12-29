from flask import Flask, render_template, redirect, url_for, session
import json

app = Flask(__name__)
app.secret_key = "flipkart_gwc_secret"

# Load products
with open("data/products.json") as f:
    products = json.load(f)

@app.route("/")
def index():
    return render_template("index.html", products=products)

@app.route("/add/<int:pid>")
def add_to_cart(pid):
    cart = session.get("cart", {})

    cart[str(pid)] = cart.get(str(pid), 0) + 1
    session["cart"] = cart

    return redirect(url_for("cart"))

@app.route("/remove/<int:pid>")
def remove_from_cart(pid):
    cart = session.get("cart", {})

    if str(pid) in cart:
        cart[str(pid)] -= 1
        if cart[str(pid)] == 0:
            del cart[str(pid)]

    session["cart"] = cart
    return redirect(url_for("cart"))

@app.route("/cart")
def cart():
    cart = session.get("cart", {})
    cart_items = []
    total = 0

    for pid, qty in cart.items():
        product = next(p for p in products if p["id"] == int(pid))
        subtotal = product["price"] * qty
        total += subtotal

        cart_items.append({
            "id": product["id"],
            "name": product["name"],
            "price": product["price"],
            "qty": qty,
            "subtotal": subtotal
        })

    return render_template("cart.html", cart_items=cart_items, total=total)

@app.route("/checkout")
def checkout():
    session.pop("cart", None)
    return render_template("checkout.html")

if __name__ == "__main__":
    app.run(debug=True)
