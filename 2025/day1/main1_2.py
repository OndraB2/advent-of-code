starting_position = 50
numbers_len = 100
numbers = [x for x in range(numbers_len)]


def get_operation_sign(operation: str) -> int:
    return -1 if operation == "L" else 1

def get_new_count(operation, old_counter: int, new_count: int) -> int:
    sign = get_operation_sign(operation)
    temp_count = old_counter + new_count * sign
    
    return numbers[temp_count % numbers_len]

def parse_line(line: str) -> (str, int):
    return line[0], int(line[1:])

zero_counter = 0
counter = starting_position

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]
    for line in lines:
        operation, count = parse_line(line)
        new_count = get_new_count(operation, counter, count)
        counter = new_count

        if new_count == 0:
            zero_counter += 1

print(zero_counter)




        


