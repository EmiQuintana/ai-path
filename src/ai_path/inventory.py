class Product:
    def __init__(self, name: str, price: int, stock: int) -> None:
        self.name = name
        self.price = price
        self.stock = stock

    def total_value(self) -> int:
        return self.price * self.stock

    def remove_stock(self, qty: int) -> None:
        if qty <= 0:
            raise ValueError(f"qty must be positive, got {qty}")
        if qty > self.stock:
            raise ValueError(
                f"Not enough stock of {self.name}: "
                f"requested {qty}, available {self.stock}"
            )
        self.stock -= qty
