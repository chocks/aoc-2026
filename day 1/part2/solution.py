from pathlib import Path
from math import prod
from typing import Counter

def main():
   lines = Path(__file__).with_name("input.txt").read_text().splitlines()
   line_counts = Counter(lines)
   least_common_three_values = [int(value) for value, _ in line_counts.most_common()[-3:]]
   print(prod(least_common_three_values))

if __name__ == "__main__":
    main()