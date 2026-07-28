with open("input.txt") as f:
    lines = f.readlines()
    combinations = [l.strip() for l in lines]

    start_position = 50
    number_array = [x for x in range(100)]
    zero_count = 0
    move = start_position
    for c in combinations:
        znamenko = 1
        operation = c[0]
        temp_move = int(c[1:])
        rotation_count_through_zero = temp_move // len(number_array)
        print("rotation_count_through_zero", rotation_count_through_zero)
        print("position", move, c)
        if operation == 'L':
            temp_move *= -1
            znamenko *= -1

        old_move = move + temp_move

        print("move", old_move)
        temp_move = move
        move = number_array[old_move % len(number_array)]
        remainder = old_move % len(number_array)
        print("new_position", move)

        if move == 0:
            zero_count += 1
        elif rotation_count_through_zero and (temp_move + remainder * znamenko < 0 or temp_move + remainder * znamenko > 99):
            print("remainder", temp_move + remainder * znamenko)
            print("vetsi or mensi")
            rotation_count_through_zero += 1    
        elif old_move < 0 or old_move > 99:
            print("vetsi or mensi")
            rotation_count_through_zero += 1
        
        zero_count += rotation_count_through_zero
        print("zero_count", zero_count)
        print()

    print(zero_count)




