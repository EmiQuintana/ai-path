import sys

import httpx


def main() -> None:
    print(f"Intérprete: {sys.executable}")
    response = httpx.get("https://api.github.com")
    print(f"Status: {response.status_code}")


if __name__ == "__main__":
    main()