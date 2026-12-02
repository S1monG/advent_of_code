
from pyparsing import line


dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def p1():
    current_char = 'r'
    distance = 0
    with open('input.txt') as f:
        line = f.readline().strip()
        for char in line:
            if dict[char] > dict[current_char]:
                d = dict[char] - dict[current_char]
            else:
                d = dict[char] + 6 - dict[current_char]
            distance += d if d != 0 else 6
            current_char = char

    return distance


def p2():
    moves = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    current_char = 'r'
    distance = 0
    with open('input.txt') as f:
        line = f.readline().strip()
        for char in line:
            moves[char] += 1

    distance += moves['r'] * 6
    for move in ['v', 'b', 'g', 'y', 'o']:
        if moves[move] > 0:
            first_move_distance = (dict[move] - dict[current_char]) if dict[move] > dict[current_char] else (dict[move] + 6 - dict[current_char])
            next_moves_distance = (moves[move]-1) * 6
            distance += next_moves_distance + first_move_distance
            current_char = move

    return distance

if __name__ == '__main__':
    print(f"Part 1: {p1()}")
    print(f"Part 2: {p2()}")