"""
DATA 4000 – Python with AI (Loops)
File: checkout.py
Author: Elias Bekdas
Description: Retail checkout simulation with input validation.
"""

def main() -> None:
    prices: list[float] = []
    while True:
        raw = input("Enter item price (0 to finish): ").strip()
        try:
            price = float(raw)
        except ValueError:
            print("Invalid price. Try again.")
            continue

        if price < 0:
            print("Price cannot be negative.")
            continue
        if price == 0:
            break
        prices.append(price)

    count = len(prices)
    total = sum(prices)
    avg = total / count if count else 0.0

    print("\n--- Checkout Summary ---")
    print(f"Items: {count}")
    print(f"Total: ${total:.2f}")
    print(f"Average per item: ${avg:.2f}")

if __name__ == "__main__":
    main()
