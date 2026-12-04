from pprint import pprint

from pydantic import ValidationError

from ai_path.models import Product


def main() -> None:
    data = {"name": "mouse", "price": "20.5", "stock": 4}
    product = Product.model_validate(data)
    print(product.model_dump())

    invalid = {"name": "", "price": -1, "stock": "abc"}
    try:
        Product.model_validate(invalid)
    except ValidationError as error:
        pprint(error.errors(include_url=False))


if __name__ == "__main__":
    main()
