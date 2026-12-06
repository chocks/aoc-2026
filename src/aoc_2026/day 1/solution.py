from typing import Literal
from collections import Counter
from math import prod

Selection = Literal["most", "least"]

def calculate_product(
        values: list[str],
        selection: Selection = "most",
        count: int = 3
) -> int:
    if count < 1:
        raise ValueError("Count should be greater than zero.")

    if len(values) < count:
        raise ValueError("At least {count} values are required.")

    try:
        line_counts = Counter[int](int(value) for value in values)
    except ValueError as exc:
        raise ValueError("All values must be integers")

    if selection == "most":
        selected = line_counts.most_common(3)
    elif selection == "least":
        selected = line_counts.most_common()[-count:]

    return prod(v for v, _ in selected)

def main() -> None:
    calculate_product([])

if __name__ == "__main__":
    main()