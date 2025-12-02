import re

with open('d:/AoC2025/day2/day2.txt') as f:
    lines = f.read().split(",")
    print(lines)

calculate = 0

for line in lines:
    therange = line.split("-")
    lower, upper = int(therange[0]), int(therange[1])
    for i in range(lower, upper + 1):
        check = bool(re.fullmatch(r"(.+)\1+", str(i)))
        if check == True: 
            print(i)
            calculate += i
print("Total:", calculate)
