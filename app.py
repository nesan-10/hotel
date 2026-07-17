from flask import Flask, render_template, request

app = Flask(__name__)

# Menu with prices
MENU = {
    "Idly": 10,
    "Dosa": 40,
    "Vada": 15,
    "Pongal": 50,
    "Sambar Rice": 60,
    "Curd Rice": 55,
    "Rasam Rice": 50,
    "Poori": 45,
    "Chapathi": 20
}


@app.route("/")
def home():
    return render_template("index.html", menu=MENU)


@app.route("/bill", methods=["POST"])
def bill():

    bill_items = []
    subtotal = 0

    for item, price in MENU.items():

        quantity = request.form.get(item)

        if quantity == "":
            quantity = 0

        quantity = int(quantity)

        if quantity > 0:
            total = quantity * price

            bill_items.append({
                "name": item,
                "price": price,
                "quantity": quantity,
                "total": total
            })

            subtotal += total

    gst = subtotal * 0.05
    grand_total = subtotal + gst

    return render_template(
        "bill.html",
        items=bill_items,
        subtotal=subtotal,
        gst=gst,
        grand_total=grand_total
    )


if __name__ == "__main__":
    app.run(debug=True)