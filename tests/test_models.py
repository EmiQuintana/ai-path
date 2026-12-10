import pytest
from pydantic import ValidationError

from ai_path.models import Product


@pytest.mark.parametrize(
    "payload",
    [
        {"name": "", "price": 10, "stock": 1},
        {"name": "teclado", "price": 0, "stock": 1},
        {"name": "teclado", "price": 10, "stock": -1},
        {"name": "teclado", "price": 10, "stock": 1, "discount": 1.5},
    ],
    ids=["empty-name", "zero-price", "negative-stock", "discount-too-high"]
)
def test_invalid_product_raises_validation_error(payload: dict) -> None:
    with pytest.raises(ValidationError):
        Product.model_validate(payload)


def test_price_string_is_converted_to_float() -> None:
    product = Product.model_validate({"name": "mouse", "price": "20.5", "stock": 4})

    assert product.price == 20.5
    assert isinstance(product.price, float)
