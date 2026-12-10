from fastapi import FastAPI, HTTPException, status

from ai_path.models import Product, ProductOut

app = FastAPI()

products: dict[int, Product] = {
    1: Product(name="teclado", price=45, stock=3),
    2: Product(name="mouse", price=20, stock=0),
}


def to_response(product_id: int, product: Product) -> ProductOut:
    return ProductOut(id=product_id, **product.model_dump())


@app.get("/products")
def list_products(in_stock: bool = False) -> list[ProductOut]:
    return [
        to_response(product_id, product)
        for product_id, product in products.items()
        if not in_stock or product.stock > 0
    ]


@app.get("/products/{product_id}")
def get_product(product_id: int) -> ProductOut:
    product = products.get(product_id)
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product {product_id} not found",
        )
    return to_response(product_id, product)


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: Product) -> ProductOut:
    product_id = max(products, default=0) + 1
    products[product_id] = product
    return to_response(product_id, product)
