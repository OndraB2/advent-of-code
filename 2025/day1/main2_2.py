starting_position = 50
min = 0
max = 99
numbers_len = max + 1 
numbers = [x for x in range(numbers_len)]


def get_operation_sign(operation: str) -> int:
    return -1 if operation == "L" else 1

def get_new_count(operation, old_counter: int, new_count: int) -> int:
    sign = get_operation_sign(operation)
    move = new_count * sign
    temp_count = old_counter + move

    number = numbers[temp_count % numbers_len]

    zero_over_count = abs(move) // numbers_len

    counter_remainder = old_counter % numbers_len
    move_remainder = abs(move) % numbers_len

    remainders_count = counter_remainder + move_remainder * sign

    if old_counter != 0 and remainders_count not in (min, numbers_len) and (remainders_count < min or remainders_count > numbers_len):
        zero_over_count += 1      

    if number == 0:
        zero_over_count += 1
    return number, zero_over_count

def parse_line(line: str) -> (str, int):
    return line[0], int(line[1:])

zero_counter = 0
counter = starting_position

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]
    for line in lines:
        operation, count = parse_line(line)
        new_count, zero_over_count = get_new_count(operation, counter, count)
        counter = new_count
        zero_counter += zero_over_count

print(zero_counter)




        


