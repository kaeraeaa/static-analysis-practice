
"""A simple application for calculating the total cost of products."""


def calculate_total(price: float, quantity: int) -> float:
    """Calculate the total cost of a product."""
    return price * quantity


def main() -> None:
    """Run the application."""
    price = 25.0
    quantity = 4
    total = calculate_total(price, quantity)

    print(f"Total cost: {total:.2f}")


if __name__ == "__main__":
    main()
