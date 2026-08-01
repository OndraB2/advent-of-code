INGREDIENTS_DIVIDER = ''


def parse_ranges(ranges: list[str]) -> list[range]:
    ranges_lst = []

    for rng in ranges:
        min, max = [int(x) for x in rng.split("-")]
        ranges_lst.append(range(min, max+1))

    return ranges_lst

def is_range_invalid(rng: range) -> bool:
    return list[rng] and rng.stop == -1

def divide_ranges(range1: range, range2: range)-> tuple[range, range]:
    # nechat range 1 a oseknout range2 - vytvorit nový
    new_range2 = None
    if (range1.start <= range2.start and range1.stop in range2):
        new_range2 = range(range1.stop, range2.stop)
    elif (range1.stop >= range2.stop and range1.start in range2):
        new_range2 = range(range2.start, range1.start)

    return range1, new_range2

def remove_overlapping_ranges(ranges: list[range]):
    for j in range(len(ranges)):
        for i in range(len(ranges)):
            if i == j or is_range_invalid(ranges[i]) or is_range_invalid(ranges[j]):
                continue
            if ranges[j].start <= ranges[i].start and ranges[j].stop >= ranges[i].stop:
                ranges[i] = range(-1)
            if (ranges[j].start <= ranges[i].start and ranges[j].stop in ranges[i]) or (ranges[j].stop >= ranges[i].stop and ranges[j].start in ranges[i]):
                ranges[j], ranges[i] = divide_ranges(ranges[j], ranges[i])

    return [rng for rng in ranges if not is_range_invalid(rng)]

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]
    
    divider_i = lines.index(INGREDIENTS_DIVIDER)
    fresh_ing_ranges = lines[:divider_i]

    ranges_lst = parse_ranges(fresh_ing_ranges)
    ranges_lst= remove_overlapping_ranges(ranges_lst)

    fresh_ing_count = 0
    for rng in ranges_lst:
        fresh_ing_count += rng.stop - rng.start
        
    print("fresh_ing_count", fresh_ing_count)