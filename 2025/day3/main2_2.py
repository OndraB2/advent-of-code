# napřed projet celou line a najít nejdelší číslo, které musí mít minimálně dalších 11 znaků
# dalším kole budu hledat druhý znak, tekže začnu za pozicí prvního znaku, který musí mít minimálně dalších 10 znaků atd.

NUMBER_LEN = 12

class Item:
    def __init__(self, number, index):
        self.number = number
        self.index = index

    def __str__(self):
        return f"{self.number}: {self.index}"


def get_highest_item_by_value(items) -> Item:
    return max(items, key=lambda item: item.number)


def clear_number_array_from_index(number_list: list[int], index: int) -> list[int]:
    length = len(number_list)
    return number_list[:index] + (length - index) * [-1]


def get_highest_number(line: str) -> int:
    number_list = [-1 for _ in range(NUMBER_LEN) ]
    line_len = len(line)

    numbers_found = 0
    index_start_from = 0
    while numbers_found < NUMBER_LEN:
        candidates = []
        for index in range(index_start_from, line_len):
            number_str = line[index]

            missing_numbers_count = NUMBER_LEN - numbers_found
            if not missing_numbers_count:
                break

            number = int(number_str)

            if number > int(number_list[numbers_found])  and index <= line_len - NUMBER_LEN + numbers_found:
                candidates.append(Item(number_str, index))


        highest_number_item = get_highest_item_by_value(candidates)

        number_list[numbers_found] = highest_number_item.number
        index_start_from = highest_number_item.index + 1
        numbers_found += 1
        clear_number_array_from_index(number_list, numbers_found)

    return int("".join(number_list))


with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

    sum_of_numbers = 0
    for line in lines:
        number = get_highest_number(line)
        sum_of_numbers += number

print("sum_of_numbers", sum_of_numbers)
