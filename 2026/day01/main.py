
def p1():
    id_dict = {}
    with open('input.txt') as f:
        for line in f.readlines():
            line = line.strip()
            if line in id_dict:
                id_dict[line] += 1
            else:
                id_dict[line] = 1

    sorted_dict = sorted(id_dict.items(), key=lambda x: x[1], reverse=True)
    return int(sorted_dict[0][0]) * int(sorted_dict[1][0]) * int(sorted_dict[2][0])

def p2():
    id_dict = {}
    with open('input.txt') as f:
        for line in f.readlines():
            line = line.strip()
            if line in id_dict:
                id_dict[line] += 1
            else:
                id_dict[line] = 1

    sorted_dict = sorted(id_dict.items(), key=lambda x: x[1])
    return int(sorted_dict[0][0]) * int(sorted_dict[1][0]) * int(sorted_dict[2][0])

if __name__ == '__main__':
    print(f"Part 1: {p1()}")
    print(f"Part 2: {p2()}")