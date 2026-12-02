from input_fetcher import get_input


distances: dict[str, int] = {"rr": 6, "ro": 1, "ry": 2, "rg": 3, "rb": 4, "rv": 5,
                             "or": 5, "oo": 6, "oy": 1, "og": 2, "ob": 3, "ov": 4,
                             "yr": 4, "yo": 5, "yy": 6, "yg": 1, "yb": 2, "yv": 3,
                             "gr": 3, "go": 4, "gy": 5, "gg": 6, "gb": 1, "gv": 2,
                             "br": 2, "bo": 3, "by": 4, "bg": 5, "bb": 6, "bv": 1,
                             "vr": 1, "vo": 2, "vy": 3, "vg": 4, "vb": 5, "vv": 6,
                             }

    

def parse_input(text: str) -> list:
    """Parse raw puzzle input into a list"""
    instructions: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        instructions.append(line)
    return list(instructions[0])

def part1(instructions: list[str]) -> int:
    """Compute the answer for part 1."""
    count = 0
    position=""
    for instruction in instructions:
        if count == 0:
            position="r"
        count += distances[position+instruction]
        position = instruction
    return (count)



def part2(instructions: list[int]) -> int:
    """Compute the answer for part 2."""


def main() -> None:
    raw = get_input(year=2026, day=2)
    instructions = parse_input(raw)

    answer1 = part1(instructions)
    #answer2 = part2(instructions)

    print("Answer to part one:", answer1)
    #print("Answer to part two:", answer2)


if __name__ == "__main__":
    main()