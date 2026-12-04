
def equal_positions(line, seq_len):
    seq = ["?"] * seq_len
    end = 0
    while end < len(line):
        seq_pos = end % seq_len
        char = line[end]
        if char != "?":
            if seq[seq_pos] != "?" and seq[seq_pos] != char:
                return False
            seq[seq_pos] = char
        end += 1
    return True

# for part one there is always exactly one repeating sequence
def solve_line(line):
    for seq_len in range(1, len(line)):
        # check if the sequence of length i repeats until the end of the line
        if equal_positions(line, seq_len):
            return seq_len

    return len(line)


def p1():
    with open('test_input.txt') as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]

        nbr_instructions = 0
        for line in lines:
            i = solve_line(line)
            nbr_instructions += i

    return nbr_instructions


def p2():
    with open('input.txt') as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]
        big_line = "".join(lines)

        nbr_instructions = solve_line(big_line)

    return nbr_instructions

if __name__ == '__main__':
    print(f"Part 1: {p1()}")
    print(f"Part 2: {p2()}")
