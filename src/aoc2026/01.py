from input_fetcher import get_input
import collections 


def parse_input(text: str) -> list:
    """Parse raw puzzle input into a list"""
    instructions: list[int] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        instructions.append(int(line))
    return instructions

def part1(instructions: list[int]) -> int:
    """Compute the answer for part 1."""
    freq = collections.Counter(instructions)
    most_common = freq.most_common(3)
    answer = most_common[0][0] * most_common[1][0] * most_common[2][0]
    return(answer)
    


def part2(instructions: list[int]) -> int:
    """Compute the answer for part 2."""
    freq = collections.Counter(instructions)
    less_common = freq.most_common()[:-4:-1]
    answer = less_common[0][0] * less_common[1][0] * less_common[2][0]
    return(answer)


def main() -> None:
    raw = get_input(year=2026, day=1)
    instructions = parse_input(raw)

    answer1 = part1(instructions)
    answer2 = part2(instructions)

    print("Answer to part one:", answer1)
    print("Answer to part two:", answer2)


if __name__ == "__main__":
    main()