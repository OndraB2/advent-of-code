START_CHAR = "S"
SPLITTER_CHAR = "^"
BEAM_CHAR = "|"
EMPTY_CHAR = "."

def print_array(array: list[str]):
    for row in array:
        print(row)
    print()

with open("input.txt") as f:
    array = [line.strip() for line in f.readlines()]

    row_count = len(array)
    col_count = len(array[0])

    line_values = [0 for _ in range(col_count)]

    start_index = array[0].index(START_CHAR)
    line_values[start_index] = 1

    for row_i, row in enumerate(array):
        for col_i, char in enumerate(row):
            if char == SPLITTER_CHAR:
                line_values[col_i-1] += line_values[col_i]    
                line_values[col_i+1] += line_values[col_i]  
                line_values[col_i] = 0

    print(sum(line_values))
