with open("input.txt") as f:
    lines = f.readlines()
    combinations = [l.strip() for l in lines]

    start_position = 50
    number_array = [x for x in range(100)]
    zero_count = 0
    move = start_position
    for c in combinations:
        operation = c[0]
        temp_move = int(c[1:])
        if operation == 'L':
            temp_move *= -1
        move += temp_move
        new_number = number_array[move % len(number_array)]
        if new_number == 0:
            zero_count += 1

    print(zero_count)




