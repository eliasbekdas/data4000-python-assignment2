"""
DATA 4000 – Python with AI (Loops)
File: portfolio.py
Author: Elias Bekdas
Description: Compute portfolio total and simulate daily price changes.
"""

import random

def portfolio_value(p: dict[str, dict[str, float]]) -> float:
    total = 0.0
    for sym, info in p.items():
        total += info["shares"] * info["price"]
    return total

def main() -> None:
    portfolio = {
        "AAPL": {"shares": 10, "price": 170.0},
        "TSLA": {"shares": 4, "price": 250.0},
        "AMZN": {"shares": 2, "price": 130.0},
    }

    print(f"Initial total: ${portfolio_value(portfolio):.2f}")

    # Bonus: 5 simulated days of ±5% random movement
    days = 5
    for d in range(1, days + 1):
        for sym, info in portfolio.items():
            factor = random.uniform(0.95, 1.05)
            info["price"] *= factor
        print(f"Day {d} total: ${portfolio_value(portfolio):.2f}")

if __name__ == "__main__":
    main()
