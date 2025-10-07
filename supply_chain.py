"""
DATA 4000 – Python with AI (Loops)
File: supply_chain.py
Author: Elias Bekdas
Description: Aggregate inventory across all warehouses.
"""

def main() -> None:
    warehouses = [
        {"name": "Warehouse A", "inventory": {"apples": 100, "bananas": 150}},
        {"name": "Warehouse B", "inventory": {"apples": 200, "bananas": 100}},
    ]

    totals: dict[str, int] = {}
    for w in warehouses:
        inv = w["inventory"]
        for item, qty in inv.items():
            totals[item] = totals.get(item, 0) + qty

    print("--- Total Stock Across Supply Chain ---")
    for item in sorted(totals):
        print(f"{item:<10} : {totals[item]}")

if __name__ == "__main__":
    main()
