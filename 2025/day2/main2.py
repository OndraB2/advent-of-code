def parse_range(range: str) -> (int, int):
    numbers = range.split("-")
    return int(numbers[0]), int(numbers[1])

def is_number_even(number: int) -> bool:
    return number % 2 == 0

def split_string_to_chunks(string: str, chunk_size) -> list[str]:
    return [string[x:x+chunk_size] for x in range(0, len(string), chunk_size)]

def is_number_invalid(number: int) -> bool:
    unique_parts = set()
    str_number = str(number)
    length = len(str_number)

    half_len = int(length / 2)
    
    for i in range(1, half_len+1):
        unique_parts = set(split_string_to_chunks(str_number, i))
         
        if len(unique_parts) == 1:
            return True
    return False


with open("input.txt") as f:
    content = f.read()
    sum_of_invalid_numbers = 0
    range_list = content.split(",")

    for _range in range_list:
        min, max = parse_range(_range)
        for i in range(min, max+1):
            
            if is_invalid := is_number_invalid(i):
                sum_of_invalid_numbers += i

print(sum_of_invalid_numbers)