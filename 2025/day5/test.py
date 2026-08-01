# test_calculator.py
from main2 import divide_ranges

def test_divide_ranges():
    range1 = range(1,6) # [1, 2, 3, 4, 5]
    range2 = range(4,8) # [4, 5, 6, 7]

    range1, range2 = divide_ranges(range1, range2)

    assert list(range1) == [1, 2, 3, 4, 5]
    assert list(range2) == [6, 7]
    assert sorted(list(range1) + list(range2)) == list(set(range1) | set(range2))


    range1 = range(4,8) # [4, 5, 6, 7]
    range2 = range(1,6) # [1, 2, 3, 4, 5]

    range1, range2 = divide_ranges(range1, range2)

    assert list(range1) == [4, 5, 6, 7]
    assert list(range2) == [1, 2, 3]
    assert sorted(list(range1) + list(range2)) == list(set(range1) | set(range2))

