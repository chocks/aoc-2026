def travel_cost(
        waypoints: str,
        program: str,
) -> int:
    total_cost = 0
    position = 0

    for char in program:
        while True:
            position = (position + 1) % len(waypoints)
            total_cost += 1
            if waypoints[position] == char:
                break

    return total_cost

def rearrange(s: str):
    pattern = "roygbv"

    # Character positions
    weights = {char: i for i, char in enumerate(pattern)}

    # Always start with r if available
    result = "r" if "r" in s else min(s, key=weights.get)

    remaining = list(s)
    remaining.remove(result)

    while remaining:
        last = weights[result[-1]]

        # Find the character with the greatest distance
        next_char = max(
            remaining,
            key=lambda c: (weights[c] - last) % 6 or 6
        )

        result += next_char
        remaining.remove(next_char)

    return result


def main():
    program = 'jdhfjksdfbjb'
    program_rearr = rearrange(program)
    cost = travel_cost('jcwje', program_rearr)
    print(f"Cost is : {cost}")

if __name__ == "__main__":
    main()
