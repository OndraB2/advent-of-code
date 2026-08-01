INGREDIENTS_DIVIDER = ''


def parse_ranges(ranges: list[str]) -> list[range]:
    ranges_lst = []
    ranges.sort(key=lambda range: int(range.split("-")[0]))

    for rng in ranges:
        min, max = [int(x) for x in rng.split("-")]
        ranges_lst.append(range(min, max+1))

    return ranges_lst

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]
    
    divider_i = lines.index(INGREDIENTS_DIVIDER)
    fresh_ing_ranges = lines[:divider_i]

    avai_ingredients = sorted(lines[divider_i +1:], key=lambda ingredient: int(ingredient))

    ranges_lst = parse_ranges(fresh_ing_ranges)

    fresh_ing_count = 0 
    
    for ing in avai_ingredients:
        ing_val = int(ing)
        for rng in ranges_lst:
            if ing_val < rng.start:
                break # Give up early because all subsequent ranges will be even larger.

            if ing_val in rng:
                fresh_ing_count += 1
                break

    print()
    print(fresh_ing_count)