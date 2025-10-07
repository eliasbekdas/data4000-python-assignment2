"""
DATA 4000 – Python with AI (Loops)
File: growth_projection.py
Author: Elias Bekdas
Description: 10-year revenue projection with a constant growth rate.
"""

def main() -> None:
    initial = float(input("Initial revenue: ").strip())
    rate_pct = float(input("Growth rate (%) : ").strip())
    rate = rate_pct / 100

    value = initial
    print("\nYear | Revenue")
    print("--------------")
    for year in range(1, 11):
        value *= (1 + rate)
        print(f"{year:>4} | ${value:,.2f}")

if __name__ == "__main__":
    main()
