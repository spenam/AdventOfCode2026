from input_fetcher import get_input

def parse_input(text: str) -> list:
    """Parse raw puzzle input into a list"""
    instructions: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        instructions.append(list(map(int,line.replace("#", "1").replace(".", "0"))))
    return (instructions)

def part1(instructions: list[str]) -> int:
    """Compute the answer for part 1."""
    m,n=len(instructions),len(instructions[0])
    ones = []
    count = 0
    for i in range(m):
        ones.append([l for l, e in enumerate(instructions[i]) if e == 1])
    for i in range(m):
        for j in range(i+1,m):
            intersection = sorted(list(set(ones[i]).intersection(set(ones[j]))))
            if len(intersection)>1:
                for km in range(len(intersection)):
                    for kn in range(km+1,len(intersection)):
                        if intersection[kn]-intersection[km] == j-i:
                            count += 1
    return (count)
    


def part2(instructions: list[int]) -> int:
    """Compute the answer for part 2."""
    m, n = len(instructions), len(instructions[0])

    ones = []
    for i in range(m):
        ones.append([j for j, e in enumerate(instructions[i]) if e == 1])

    # Store all positions containing 1
    positions = set()
    for i in range(m):
        for j in ones[i]:
            positions.add((i, j))

    count = 0

    for r0 in range(m):
        for c0 in ones[r0]:
            for r1 in range(m):
                for c1 in ones[r1]:

                    dr = r1 - r0
                    dc = c1 - c0

                    r2 = r1 + dc
                    c2 = c1 - dr

                    r3 = r2 - dr
                    c3 = c2 - dc

                    if (r0 <= r1 and c0 < c1
                            and (r2, c2) in positions
                            and (r3, c3) in positions):

                        count += 1

    return count
    
def main() -> None:
    raw = get_input(year=2026, day=3)
    instructions = parse_input(raw)

    answer1 = part1(instructions)
    answer2 = part2(instructions)

    print("Answer to part one:", answer1)
    print("Answer to part two:", answer2)


if __name__ == "__main__":
    main()