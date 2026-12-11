from input_fetcher import get_input


def intolist(n):
    return list(map(int, str(n)))

def listtoint(lst):
    return int(''.join(map(str,numList)))

def bksp(n):
    """Backspace function to remove the last character from a list."""
    lst = intolist(n)
    if len(lst) > 1:
        lst.pop()
    else:
        lst = [0]
    return listoint(lst)

def nine(n):
    lst = intolist(n)
    lst.append(9)
    return listoint(lst)

def two(n):
    lst = intolist(n)
    lst.append(2)
    return listoint(lst)

def timesfive(n):
    return(n*5)

def octal(n):
    return int(oct(n)[2:])

def onetonine(n):
    lst = intolist(n)
    for i in range(len(lst)):
        if lst[i]==1:
            lst[i]=9
    return listoint(lst)

def zerotothree(n):
    lst = intolist(n)
    for i in range(len(lst)):
        if lst[i]==0:
            lst[i]=3
    return listoint(lst)

def timesnine(n):
    return(n*9)

def divtwo(n):
    return(n//2)

def nine(n):
    lst = intolist(n)
    if len(lst) > 1:
        lst.append(9)
    else:
        lst = [9]
    return listoint(lst)

def two(n):
    lst = intolist(n)
    if len(lst) > 1:
        lst.append(2)
    else:
        lst = [2]
    return listoint(lst)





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
    


def part2(instructions: list[int]) -> int:
    """Compute the answer for part 2."""

    
def main() -> None:
    raw = get_input(year=2026, day=5)
    instructions = parse_input(raw)

    print(instructions)

    #answer1 = part1(instructions)
    #answer2 = part2(instructions)

    #print("Answer to part one:", answer1)
    #print("Answer to part two:", answer2)


if __name__ == "__main__":
    main()