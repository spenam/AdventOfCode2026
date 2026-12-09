from input_fetcher import get_input
from itertools import product

def parse_input(text: str) -> list:
    """Parse raw puzzle input into a list"""
    instructions: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        instructions.append(list(line))
    return (instructions)

def parse_input_whole(text: str) -> list:
    """Parse raw puzzle input into a list"""
    instructions: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        instructions += list(line)
    return (instructions)

def compare(a, b):
    return sum(0 if (x == y or '?' in (x, y)) else 1 for x, y in zip(a, b))

def permute(lst, length):
    return list(product(lst, repeat=length))

options = "roygbv"

def part1(instructions: list[str]) -> int:
    """Compute the answer for part 1."""
    count = 0
    ncount = 0
    for i in instructions:
        leni = len(i)
        min_match = {e:i.index(e) for e in i if e != "?"}
        set_min_match= set(min_match)
        lst_min_match = list(set_min_match)
        if len(min_match) < 2:
            count += 1
        else:
            start = len(lst_min_match)
            check = True
            while check == True:
                for p in permute(lst_min_match, start):
                    if len(set(p))<2:
                        continue
                    if compare(i, p*(leni//start+1)) == 0:
                        count += len(p)
                        check = False
                        break
                start += 1
        ncount += 1
    return (count)

def part2(instructions: list[int]) -> int:
    """Compute the answer for part 2."""
    count = 0
    i = instructions
    print(i)
    leni = len(i)
    min_match = {e: i.index(e) for e in i if e != "?"}
    lst_min_match = list(set(min_match))
    if len(min_match) < 2:
        count += 1
    else:
        start = len(lst_min_match)
        while True:
            # Test candidate period length `start` directly, no enumeration.
            ok = True
            for pos in range(start, leni):
                a, b = i[pos], i[pos - start]
                if a != '?' and b != '?' and a != b:
                    ok = False
                    break
            if ok:
                count += start
                break
            start += 1
    return count



    
def main() -> None:
    raw = get_input(year=2026, day=4)
    instructions = parse_input(raw)
    instructions_whole = parse_input_whole(raw)

    answer1 = part1(instructions)
    answer2 = part2(instructions_whole)

    print("Answer to part one:", answer1)
    print("Answer to part two:", answer2)


if __name__ == "__main__":
    main()