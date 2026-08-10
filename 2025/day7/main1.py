START_CHAR = "S"
SPLITTER_CHAR = "^"
BEAM_CHAR = "|"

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

    for row_i in range(2, row_count):
        splitter_indexes = find_char_indexes_in_string(array[row_i], SPLITTER_CHAR)
        beam_indexes = find_char_indexes_in_string(array[row_i-1], BEAM_CHAR)   
        if beam_indexes:
            array[row_i] = replace_char_at_indexes(array[row_i], beam_indexes, BEAM_CHAR)   
        for split_i in splitter_indexes:
            if  array[row_i - 1][split_i] == BEAM_CHAR:
                array[row_i] = array[row_i][:split_i-1] + f"{BEAM_CHAR}{SPLITTER_CHAR}{BEAM_CHAR}" + array[row_i][split_i+2:]
                split_count += 1

    print_array(array)
    print("split_count", split_count)
    

