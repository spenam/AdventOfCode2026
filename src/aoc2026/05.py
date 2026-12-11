from input_fetcher import get_input
from itertools import combinations_with_replacement


def intolist(n):
    return list(map(int, str(n)))

def listoint(lst):
    return int(''.join(map(str,lst)))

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
    if len(lst) > 1 or lst[0] != 0:
        lst.append(9)
    else:
        lst = [9]
    return listoint(lst)

def two(n):
    lst = intolist(n)
    if len(lst) > 1 or lst[0] != 0:
        lst.append(2)
    else:
        lst = [2]
    return listoint(lst)

listoffunctions = [bksp, nine, two, timesfive, octal, onetonine, zerotothree, timesnine, divtwo]
#listoffunctions = [bksp, nine, octal, onetonine, timesnine, divtwo]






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
    steps = combinations_with_replacement(listoffunctions,2)
    numbers = set()
    for f1, f2 in steps:
        for l in [2,3,9]:
            n1 = f2(f1(l))
            n2 = f1(f2(l))
            numbers.add(n1)
            numbers.add(n2)
    print(sorted(numbers))
    print(sum(sorted(numbers)))

    
    


def part2(instructions: list[int]) -> int:
    """Compute the answer for part 2."""
    numbers = {2,3,9}
    done = True
    while done:
        count = 0
        iternumbers = list(numbers)
        for s in iternumbers:
            for f in listoffunctions:
                n = f(s)
                if n < 10000 and n not in numbers:
                    numbers.add(n)
                    count += 1
            print(count)
        if count == 0:
            done = False

                
    print(sorted(numbers))
    print(sum(sorted(numbers)))

    
def main() -> None:
    raw = get_input(year=2026, day=5)
    instructions = ""

    print(instructions)

    answer1 = part1(instructions)
    answer2 = part2(instructions)

    #print("Answer to part one:", answer1)
    #print("Answer to part two:", answer2)


if __name__ == "__main__":
    main()