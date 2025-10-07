"""
DATA 4000 – Python with AI (Loops)
File: loyalty_tiers.py
Author: Elias Bekdas
Description: Assign tiers and count how many in each tier.
"""

def tier_for(amount: float) -> str:
    if amount < 1000:
        return "Bronze"
    elif amount < 5000:
        return "Silver"
    else:
        return "Gold"

def main() -> None:
    customers = {"C1": 200, "C2": 1500, "C3": 5200, "C4": 999.99, "C5": 4700}
    counts = {"Bronze": 0, "Silver": 0, "Gold": 0}

    for _, spend in customers.items():
        counts[tier_for(spend)] += 1

    print("--- Loyalty Tiers ---")
    for k in ("Bronze", "Silver", "Gold"):
        print(f"{k:<6}: {counts[k]}")

if __name__ == "__main__":
    main()
