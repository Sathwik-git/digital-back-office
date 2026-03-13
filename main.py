def turn_left(direction):
    directions = ['N', 'W', 'S', 'E']
    return directions[(directions.index(direction) + 1) % 4]


def turn_right(direction):
    directions = ['N', 'E', 'S', 'W']
    return directions[(directions.index(direction) + 1) % 4]


def move(x, y, direction):
    if direction == 'N':
        y += 1
    elif direction == 'E':
        x += 1
    elif direction == 'S':
        y -= 1
    elif direction == 'W':
        x -= 1
    return x, y



max_x, max_y = map(int, input().split())

results = []

while True:
    try:
        x, y, direction = input().split()
        x = int(x)
        y = int(y)

        commands = input().strip()

        for c in commands:

            if c == 'L':
                direction = turn_left(direction)

            elif c == 'R':
                direction = turn_right(direction)

            elif c == 'M':
                new_x, new_y = move(x, y, direction)

                if 0 <= new_x <= max_x and 0 <= new_y <= max_y:
                    x, y = new_x, new_y

        results.append(f"{x} {y} {direction}")

    except EOFError:
        break

for r in results:
    print(r)