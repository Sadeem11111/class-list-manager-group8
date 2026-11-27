# Class List Manager - Group 8
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====
# Written by: Sadeem Al-Hamdan (task 1)
def count_names(names):
    count = 0                # variable: number of names so far
    for name in names:       # loop: go through every name
        count = count + 1
    return count
# Written by: Lujain (task 2)
def search_name(names, name):
    for n in names:          # loop: check every name in the list
        if n == name:        # if: we found the name
            return True
    return False

# Written by: Mai Albluwi (task 5)
def names_starting_with(names, letter):
    result = []
    for name in names:
        if name.startswith(letter):
            result.append(name)
    return result
    # Written by: Dana Alqahtani (task 8)
def remove_duplicates(names):
    result = []              # list: names without repeats
    for name in names:       # loop: check every name
        if name not in result:   # if: not added yet
            result.append(name)
    return result
# ===== Each student adds her function ABOVE this line =====

def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    # Each student calls her function here, for example:
    print("Number of names:", count_names(names))
    print("Is Lama in the list?", search_name(names, "Lama"))
    print("Names starting with S:", names_starting_with(names, "S"))
    print("Without duplicates:", remove_duplicates(names))
main()
