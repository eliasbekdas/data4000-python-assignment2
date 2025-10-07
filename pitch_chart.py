"""
DATA 4000 – Python with AI (Loops)
File: pitch_chart.py
Author: Elias Bekdas
Description: ASCII bar chart for simple values.
"""

def main() -> None:
    values = [3, 5, 8, 10, 6]  # change as needed
    for i, v in enumerate(values, start=1):
        bar = "#" * int(v)
        print(f"Year {i}: {bar}")

if __name__ == "__main__":
    main()
