import operator
from functools import reduce

def prod(lst: list[int]) -> int:
    return reduce(operator.mul, lst)

def init_array(row_count: int, col_count: int) -> list[list[str]]:
    return [[''] * col_count for _ in range(row_count)]

def do_operation(numbers: list[str], operation: str) -> int:
    if operation == '+':
        return sum([int(x) for x in numbers])
    elif operation == '*':
        return prod([int(x) for x in numbers])


def parse_numbers_list(numbers: list[str], numbers_len: list[int]) -> list[list[str]]:
    col_count = len(numbers_len)
    row_count = len(numbers)
    array = init_array(row_count, col_count)
    for row in range(row_count):
        start = 0
        stop = 0
        for col in range(col_count):
            stop += numbers_len[col] +1
            array[row][col] = numbers[row][start:stop]  
            start += numbers_len[col] +1

    return array   

def get_numbers_from_col(numbers: list[str]) -> list[str]:
    col_count = len(numbers[0])
    row_count = len(numbers)
    parsed_numbers = [[numbers[row][col] for row in range(row_count)] for col in range(col_count)]
    cleaned_numbers = ["".join(number).replace(" ", "") for number in parsed_numbers]
    return [int(x) for x in cleaned_numbers if x]

def get_operations(opoperation_row: str) -> list[str]:
    return [op for op in opoperation_row.replace(" ", "")]


with open("input.txt") as f:
    lines = [line.strip("\n") for line in f.readlines()]
    operation_row = lines[-1]
    temp_operation_row = operation_row.replace('+', '*')
    numbers_len = [len(x) for x in temp_operation_row.split('*') if x]
    numbers_len[-1] += 1

    total_result = 0
    array = parse_numbers_list(lines, numbers_len)
    col_count = len(array[0])
    row_count = len(array)
    operations = get_operations(operation_row)
    for col in range(col_count):
        numbers = [array[row][col] for row in range(row_count - 1)]
        total_result += do_operation(get_numbers_from_col(numbers), operations[col])
    
    print(total_result)

