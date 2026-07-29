def get_highest_number(line: str) -> (int, int):
    first_highest_number = -1
    second_highest_number = -1
    length = len(line)
    for i in range(length):
        if int(line[i]) > first_highest_number and i < length -1 :
            first_highest_number = int(line[i])
            second_highest_number = -1
        elif int(line[i]) > second_highest_number:
            second_highest_number = int(line[i])

    return str(first_highest_number), str(second_highest_number)


with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

    sum_of_numbers = 0
    for line in lines:
        first, second = get_highest_number(line)
        number = int(first + second)
        sum_of_numbers += number

print("sum_of_numbers", sum_of_numbers)
