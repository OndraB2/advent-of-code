INGREDIENTS_DIVIDER = ''


def parse_ranges(ranges: list[str]) -> list[range]:
    ranges_lst = []

    for rng in ranges:
        min, max = [int(x) for x in rng.split("-")]
        ranges_lst.append(range(min, max+1))

    return ranges_lst

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]
    
    divider_i = lines.index(INGREDIENTS_DIVIDER)
    fresh_ing_ranges = lines[:divider_i]

    avai_ingredients = lines[divider_i +1:]

    ranges_lst = parse_ranges(fresh_ing_ranges)

    fresh_ing_count = 0 
    print("avai_ingredients", avai_ingredients)
    for ing in avai_ingredients:
        ing_val = int(ing)
        for rng in ranges_lst:
            if ing_val in rng:
                print(ing)
                fresh_ing_count += 1
                break
    print()
    print(fresh_ing_count)