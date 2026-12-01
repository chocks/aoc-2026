from pathlib import Path
from typing import Counter
from math import prod

def main():
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    line_counts = Counter(lines)
    top_three_most_common_values = [int(value) for value, _ in line_counts.most_common(3)]
    print(prod(top_three_most_common_values))


if __name__ == "__main__":
    main()
