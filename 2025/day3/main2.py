
class Item:
    def __init__(self, number, index):
        self.number = number
        self.index = index

    def __str__(self):
        return f"{self.number}: {self.index}"

def get_highest_number(line: str) -> (int, int):
    first_highest_number = -1
    second_highest_number = -1
    length = len(line)
    # dát si ke kazdemu číslu index (číslo, index) a poté to sortnout dle čísla a ptom to projít a dávat tam čísla ty největší, ale musí být inde následujícího čísla vyšší než čísla předchozího, které tam je uložené
    # použít seřazenou mapu a budu procházet celé seřazené od nejětšího čísla, ale aby zároveň ty největší číla pokud jsou stejné, byly od pstupně dle indexu seřazeny
    
    
    char_map = [Item(n, index) for index, n in enumerate(line)] 
    char_map.sort(key=lambda item: item.number, reverse=True)
    print([str(x) for x in char_map])
    exit()


    for i in range(length):
        if int(line[i]) > first_highest_number and i < length -1 :
            first_highest_number = int(line[i])
            second_highest_number = -1
        elif int(line[i]) > second_highest_number:
            second_highest_number = int(line[i])
    print("number", first_highest_number, second_highest_number)
    return str(first_highest_number), str(second_highest_number)


with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

    sum_of_numbers = 0
    for line in lines:
        first, second = get_highest_number(line)
        number = int(first + second)
        sum_of_numbers += number

print("sum_of_numbers", sum_of_numbers)
