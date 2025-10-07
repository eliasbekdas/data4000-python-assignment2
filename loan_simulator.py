"""
DATA 4000 – Python with AI (Loops)
File: loan_simulator.py
Author: Elias Bekdas
Description: Simulate month-by-month loan repayment.
"""

def main() -> None:
    loan = float(input("Loan amount: ").strip())
    apr = float(input("Annual interest rate (APR %) : ").strip())
    payment = float(input("Monthly payment: ").strip())

    monthly_rate = apr / 100 / 12
    balance = loan
    months = 0
    total_interest = 0.0

    while balance > 0:
        interest = balance * monthly_rate
        if payment <= interest and monthly_rate > 0:
            print("Monthly payment is too low to ever reduce the balance.")
            return
        balance = balance + interest - payment
        total_interest += interest
        months += 1

    print(f"Paid off in {months} month(s).")
    print(f"Total interest paid: ${total_interest:.2f}")

if __name__ == "__main__":
    main()
