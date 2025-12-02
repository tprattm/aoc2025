with open('d:/AoC2025/day1/day1step1') as f:
    lines = f.read().splitlines()

countzero = 0
number = 50

for line in lines:
    if line.startswith('L'):
        dial = int(line[1:])
        for i in range(1, dial + 1):
            if (number - i) % 100 == 0:
                countzero += 1
        number = (number - dial) % 100
    elif line.startswith('R'):
        dial = int(line[1:])
        for i in range(1, dial + 1):
            if (number + i) % 100 == 0:
                countzero += 1
        number = (number + dial) % 100

print("zeros:", countzero)