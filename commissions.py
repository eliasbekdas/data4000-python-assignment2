"""
DATA 4000 – Python with AI (Loops)
File: commissions.py
Author: Elias Bekdas
Description: Calculate 10% commissions and print a leaderboard.
"""

def calc_commission(amount: float, rate: float = 0.10) -> float:
    """Return commission for a given sales amount."""
    return amount * rate

def main() -> None:
    sales = {"Alice": 5000, "Bob": 7000, "Carol": 3000}
    payouts: list[tuple[str, float]] = []

    for name, amt in sales.items():
        payouts.append((name, calc_commission(amt)))

    payouts.sort(key=lambda x: x[1], reverse=True)

    print("--- Commission Leaderboard ---")
    for rank, (name, comm) in enumerate(payouts, start=1):
        print(f"{rank:>2}. {name:<10} ${comm:>8.2f}")

if __name__ == "__main__":
    main()
