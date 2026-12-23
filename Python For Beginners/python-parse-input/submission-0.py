from typing import List

def read_integers() -> List[int]:
    line = input()
    num_list = line.split(",")

    new_list = []

    for num in num_list:
        new_list.append(int(num))

    return new_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
