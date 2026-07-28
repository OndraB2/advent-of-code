def parse_range(range_str: str) -> tuple[int, int]:
    """Parses a string like '10-20' into a tuple of integers."""
    start_str, end_str = range_str.split("-")
    return int(start_str), int(end_str)

def is_number_invalid(number: int) -> bool:
    """Checks if a number is formed by any repeating sequence of digits."""
    str_number = str(number)
    length = len(str_number)
    
    # We only need to check chunk sizes up to half the length of the string
    for i in range(1, length // 2 + 1):
        # FAST FAIL: The chunk size must evenly divide the total length
        if length % i == 0:
            multiplier = length // i
            # FAST CHECK: Does repeating the prefix recreate the whole string?
            if str_number[:i] * multiplier == str_number:
                return True
                
    return False

def main():
    with open("input.txt") as f:
        range_list = f.read().strip().split(",")

    sum_of_invalid_numbers = 0

    for range_str in range_list:
        start, end = parse_range(range_str)
        # Using a generator inside sum() is still the fastest approach
        sum_of_invalid_numbers += sum(
            i for i in range(start, end + 1) if is_number_invalid(i)
        )

    print(sum_of_invalid_numbers)

if __name__ == "__main__":
    main()