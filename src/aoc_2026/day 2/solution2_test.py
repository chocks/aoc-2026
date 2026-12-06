import pytest

from solution2 import travel_cost

@pytest.mark.parametrize(
    "waypoints, program, expected",
    [
        (
            "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv",
            "obbvb",
            16,
        ),
        (
            "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv",
            "roygbv",
            11,
        ),
    ],
)
def test_travel_cost(waypoints: str, program: str, expected: int):
    assert travel_cost(waypoints, program) == expected