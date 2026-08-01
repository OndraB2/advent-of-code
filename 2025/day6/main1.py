import operator
from functools import reduce

def prod(lst: list[int]) -> int:
    return reduce(operator.mul, lst)

def do_operation(numbers: list[str], operation: str) -> int:
    if operation == '+':
        return sum([int(x) for x in numbers])
    elif operation == '*':
        return prod([int(x) for x in numbers])


with open("input.txt") as f:
    array = [[x for x in line.strip().split(" ") if x] for line in f.readlines()]
    total_result = 0
    col_count = len(array[0])
    row_count = len(array)
    for col in range(col_count):
        print([array[row_i][col] for row_i in range(row_count - 1)], array[-1][col])
        result = do_operation([array[row_i][col] for row_i in range(row_count - 1)], array[-1][col])
        total_result += result
    
    print(total_result)

