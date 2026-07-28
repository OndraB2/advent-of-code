def parse_range(range: str) -> (int, int):
    numbers = range.split("-")
    return int(numbers[0]), int(numbers[1])

def has_even_digits(number: str):
    return len(number) % 2 == 0

def is_number_invalid(number: int) -> bool:
    str_number = str(number)
    if has_even_digits(str_number):
        half_len = int(len(str_number) / 2)
        first_part = str_number[:half_len]
        second_part = str_number[half_len:]

        if first_part == second_part:
            return True
    return False


with open("input.txt") as f:
    content = f.read()
    sum_of_invalid_numbers = 0
    range_list = content.split(",")

    for _range in range_list:
        min, max = parse_range(_range)
        for i in range(min, max+1):
            is_invalid = is_number_invalid(i)
            if is_invalid:
                sum_of_invalid_numbers += i

print(sum_of_invalid_numbers)