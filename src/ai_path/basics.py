products = [
    {"name": "teclado", "price": 45, "stock": 3},
    {"name": "mouse", "price": 20, "stock": 0},
    {"name": "cable", "price": 5, "stock": 12},
]


def basics() -> None:
    in_stock = [p["name"] for p in products if p["stock"] > 0]
    print(in_stock)

    prices = {
        p["name"]: p["price"]
        for p in products
        if p["price"] > 10
    }
    print(prices)

    total = sum(p["price"] * p["stock"] for p in products)
    print(total)

    discount = products[0].get("discount", 0)
    print(discount)


if __name__ == "__main__":
    basics()
