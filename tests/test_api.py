import pytest
from fastapi.testclient import TestClient

from ai_path.api import app, products
from ai_path.models import Product
from collections.abc import Iterator


def seed_products() -> dict[int, Product]:
    return {
        1: Product(name="teclado", price=45, stock=3),
        2: Product(name="mouse", price=20, stock=0),
    }


@pytest.fixture(autouse=True)
def reset_products() -> None:
    products.clear()
    products.update(seed_products())


@pytest.fixture
def client() -> Iterator[TestClient]:
    with TestClient(app) as test_client:
        yield test_client


def test_create_product_is_persisted(client: TestClient) -> None:
    response = client.post("/products", json={"name": "cable", "price": 5, "stock": 12})
    assert response.status_code == 201

    created = client.get(f"/products/{response.json()['id']}")
    assert created.status_code == 200
    assert created.json()["name"] == "cable"


def test_list_products_returns_initial_two(client: TestClient) -> None:
    response = client.get("/products")

    assert response.status_code == 200
    body = response.json()
    assert [product["name"] for product in body] == ["teclado", "mouse"]


def test_list_products_in_stock_returns_only_keyboard(client: TestClient) -> None:
    response = client.get("/products", params={"in_stock": True})

    assert response.status_code == 200
    body = response.json()
    assert [product["name"] for product in body] == ["teclado"]


def test_get_missing_product_returns_404(client: TestClient) -> None:
    response = client.get("/products/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Product 999 not found"


def test_create_invalid_product_reports_failing_fields(client: TestClient) -> None:
    response = client.post("/products", json={"name": "", "price": -1, "stock": 1})

    assert response.status_code == 422
    failing = {error["loc"][-1] for error in response.json()["detail"]}
    assert failing == {"name", "price"}
