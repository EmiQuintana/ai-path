from ai_path.inventory import Product


def main() -> None:
    product = Product("teclado", 45, 3)
    try:
        product.remove_stock(5)
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
