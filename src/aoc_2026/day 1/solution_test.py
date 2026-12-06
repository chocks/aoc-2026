
import pytest
from typing import Literal

from solution import calculate_product, Selection


@pytest.mark.parametrize(
    "values, selection, expected",
    [
        (["1", "1", "1", "2", "2", "3"], "most", 6),
        (["1", "1", "1", "2", "2", "3", "4", "4"], "least", 24),
        (["1", "1", "2", "2", "3", "5", "5", "7", "6"], "most", 10),
    ],
)
def test_calculate_product(values: list[str], selection: Selection, expected: Literal[6, 24]):
    assert calculate_product(values, selection) == expected