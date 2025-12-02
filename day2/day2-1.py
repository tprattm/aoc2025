with open('d:/AoC2025/day2/day2.txt') as f:
    lines = f.read().split(",")
    print(lines)

calculate = 0

for line in lines:
    therange = line.split("-")
    lower, upper = int(therange[0]), int(therange[1])
    for i in range(lower, upper + 1):
        text = str(i)
        midpoint = len(text) // 2
        first_half = text[:midpoint]   
        second_half = text[midpoint:]
        if first_half == second_half:
            print(i)
            calculate += i
print("Total:", calculate)