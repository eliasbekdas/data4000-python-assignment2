"""
DATA 4000 – Python with AI (Loops)
File: survey.py
Author: Elias Bekdas
Description: Count survey responses and print market shares.
"""

def main() -> None:
    # Option A: prompt the user (blank = use demo data)
    raw = input("Enter choices (comma-separated) or press Enter for demo: ").strip()
    if raw:
        responses = [x.strip().lower() for x in raw.split(",") if x.strip()]
    else:
        responses = ["coffee", "tea", "coffee", "soda"]  # demo

    counts: dict[str, int] = {}
    for choice in responses:
        counts[choice] = counts.get(choice, 0) + 1

    total = len(responses)
    print("\n--- Market Share ---")
    for item in sorted(counts):
        pct = (counts[item] / total) * 100 if total else 0
        print(f"{item}: {pct:.0f}%")

if __name__ == "__main__":
    main()
