START_CHAR = "S"
SPLITTER_CHAR = "^"
BEAM_CHAR = "|"
EMPTY_CHAR = "."

class Cord:
    def __init__(self, col_i, row_i):
        self.col_i = col_i
        self.row_i = row_i

    def __str__(self):
        return f"(col: {self.col_i}, row: {self.row_i})"

class Splitter:
    def __init__(self, cord: Cord, value = 0):
        self.cord = cord
        self.value = value

    def __str__(self):
        return f"({str(self.cord)}: {self.value})"
    
    def update_value(self, new_value: int):
        self.value += new_value # tady nevím jestli += nebo jen =
        return self


def get_splitter_array(array: list[str]) -> list[Splitter]:
    splitters = []
    for row_i in range(len(array)):
        indexes = find_char_indexes_in_string(array[row_i], SPLITTER_CHAR)
        for i in indexes:
            if not splitters:
                splitters.append(Splitter(Cord(col_i=i, row_i=row_i), 1))
                continue
            splitters.append(Splitter(Cord(col_i=i, row_i=row_i)))

    return splitters

def is_same_cords(cord1: Cord, cord2: Cord) -> bool:
    return cord1.row_i == cord2.row_i and cord1.col_i == cord2.col_i

# def get_splitter_index(splitter_array: list[Splitter], cord: Cord) -> int | None:
#     for i, splt in enumerate(splitter_array):
#         if is_same_cords(splt.cord, cord):
#             return i
#     return None

def check_sides_for_splitter(row: str, beam_cord: Cord, splitter_array: list[Splitter]) -> int:
    value = 0

    row_len = len(row)
    print(row)
    rng = range(row_len)
    if (beam_cord.col_i -1) in rng:
        # left side
        if row[beam_cord.col_i - 1] == SPLITTER_CHAR:
            print("jsem left")
            value += [split for split in splitter_array if is_same_cords(split.cord,  Cord(beam_cord.col_i - 1, beam_cord.row_i))][0].value


    if (beam_cord.col_i + 1) in rng:
        # right side
        if row[beam_cord.col_i + 1] == SPLITTER_CHAR:
            print("jsem right")
            value += [split for split in splitter_array if is_same_cords(split.cord, Cord(beam_cord.col_i + 1, beam_cord.row_i))][0].value

    print(value)
    return value

def get_beam_value_above_splitter(array: list[str], splitter_index: int, splitter_array: list[Splitter]) -> int:
    row_count = len(array)
    col_count = len(array[0])
    value = 0

    i = 1
    while True:
        splitter_cord = splitter_array[splitter_index].cord
        print(splitter_cord)

        row_i = splitter_cord.row_i - i
        col_i = splitter_cord.col_i
        if row_i not in range(row_count):
            break

        char = array[row_i][col_i]
        value += check_sides_for_splitter(array[row_i], Cord(splitter_cord.col_i, row_i), splitter_array)

        if char in [START_CHAR, BEAM_CHAR, SPLITTER_CHAR]:
            break
        i += 1

    # print(value)

    return value



def print_array(array: list[str]):
    for row in array:
        print(row)
    print()

def find_char_indexes_in_string(string: str, char: str) -> list[int]:
    return [i for i, x in enumerate(string) if x == char]

def replace_char_at_indexes(string: str, indexes: list[int], new_char: str) -> str:
    for i in indexes:
        string = string[:i] + new_char + string[i+1:]

    return string

with open("input.txt") as f:
    array = [line.strip() for line in f.readlines()]
    start_index = array[0].index(START_CHAR)
    array[1] = array[1][:start_index] + BEAM_CHAR + array[1][start_index+1:]
    print_array(array)

    row_count = len(array)
    col_count = len(array[0])
    split_count = 0

    splitter_array = get_splitter_array(array)
    print([str(x) for x in get_splitter_array(array)])
    for i, split in enumerate(splitter_array):
        split_count += get_beam_value_above_splitter(array, i, splitter_array)
        splitter_array[i] = splitter_array[i].update_value(get_beam_value_above_splitter(array, i, splitter_array))


    # for row_i in range(2, row_count):
    #     splitter_indexes = find_char_indexes_in_string(array[row_i], SPLITTER_CHAR)
    #     beam_indexes = find_char_indexes_in_string(array[row_i-1], BEAM_CHAR)   
    #     if beam_indexes:
    #         array[row_i] = replace_char_at_indexes(array[row_i], beam_indexes, BEAM_CHAR)   
    #     for split_i in splitter_indexes:
    #         if  array[row_i - 1][split_i] == BEAM_CHAR:
    #             array[row_i] = array[row_i][:split_i-1] + f"{BEAM_CHAR}{SPLITTER_CHAR}{BEAM_CHAR}" + array[row_i][split_i+2:]
    #             split_count += 1

    print_array(splitter_array)
    print("split_count", split_count)
    

