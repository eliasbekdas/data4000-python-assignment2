"""
DATA 4000 – Python with AI (Loops)
File: expenses.py
Author: Elias Bekdas
Description: Compute category totals and grand total for expenses.
"""

def main() -> None:
    expenses: dict[str, list[float]] = {
        "Travel": [500, 200],
        "Meals": [40, 60, 30],
        "Supplies": [100],
    }

    print("--- Expense Summary ---")
    grand_total = 0.0
    for cat, amounts in expenses.items():
        subtotal = 0.0
        for a in amounts:
            subtotal += a
        grand_total += subtotal
        print(f"{cat:<10} : ${subtotal:>8.2f}")

    print("-" * 26)
    print(f"{'Grand Total':<10} : ${grand_total:>8.2f}")

if __name__ == "__main__":
    main()
