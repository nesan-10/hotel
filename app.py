from flask import Flask, render_template, request

app = Flask(__name__)

# Menu with prices
MENU = {
    "Idly": 5,
    "Dosa": 25,
    "Vada": 10,
    "Pongal": 30,
    "Sambar Rice": 40,
    "Curd Rice": 35,
    "Rasam Rice": 20,
    "Poori": 15,
    "Chapathi": 15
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
    app.run(debug=False)