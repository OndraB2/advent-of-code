COLS_COUNT = -1
ROWS_COUNT = -1
PAPER_ROLL_CHAR = "@"

POSITION_CHANGE_VARIANTS = [-1, 0, 1]

class Cord:
    def __init__(self, col_i, row_i):
        self.col_i = col_i
        self.row_i = row_i

    def __str__(self):
        return f"({self.col_i},{self.row_i})"


def are_cords_same(cord1, cord2) -> bool:
    if cord1.col_i == cord2.col_i and cord1.row_i == cord2.row_i:
        return True
    return False

def are_coordinates_inside_grid(position: Cord) -> bool:
    if (0 <= position.row_i < ROWS_COUNT) and (0 <= position.col_i < COLS_COUNT):
        return True
    return False

def get_the_eight_adjacent_chars_around(grid: list[str], position: Cord) -> list[str]:
    adjacent_chars = []
    for row_pos_change in POSITION_CHANGE_VARIANTS:
        for col_pos_change in POSITION_CHANGE_VARIANTS:
            row_i = position.row_i + row_pos_change
            col_i = position.col_i + col_pos_change
            new_position = Cord(col_i, row_i)

            if not are_coordinates_inside_grid(Cord(col_i, row_i)) or are_cords_same(new_position, position):
                continue

            adjacent_chars.append(grid[row_i][col_i])
    return adjacent_chars

def count_paper_rolls(chars: list[str]) -> int:
    return chars.count(PAPER_ROLL_CHAR)



with open("input.txt") as f:
    grid = [line.strip() for line in f.readlines()]
    ROWS_COUNT = len(grid)
    COLS_COUNT = len(grid[0])
    total_count = 0
    while True:
        # To avoid having to use a `while True` loop and iterate through the entire array every time, you could record the coordinates of where the paper was removed each time, and then only process the neighbors that might have been affected by it.
        count_of_available_rolls = 0
        for row_i in range(ROWS_COUNT):
            for col_i in range(COLS_COUNT):
                if grid[row_i][col_i] == PAPER_ROLL_CHAR:
                    adjacent_chars = get_the_eight_adjacent_chars_around(grid, Cord(col_i, row_i))
                    paper_rolls_count = count_paper_rolls(adjacent_chars)
                    if paper_rolls_count < 4:
                        grid[row_i] = grid[row_i][:col_i] + '.' + grid[row_i][col_i+1:] 
                        count_of_available_rolls += 1
        total_count += count_of_available_rolls
        if count_of_available_rolls == 0:
            break
        

print("total_count", total_count)