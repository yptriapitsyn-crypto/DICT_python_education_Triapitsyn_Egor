import random

while True:
    raw = input("How many pencils would you like to use:\n")
    if not raw.isdigit():
        print("The number of pencils should be numeric")
        continue
    pencils = int(raw)
    if pencils <= 0:
        print("The number of pencils should be positive")
        continue
    break

while True:
    player = input("Who will be the first (John, Jack):\n")
    if player not in ("John", "Jack"):
        print("Choose between 'John' and 'Jack'")
        continue
    break

while pencils > 0:
    print("|" * pencils)
    print(f"{player}'s turn:")
    if player == "Jack":
        rem = pencils % 4
        if rem == 0:
            taken = 3
        elif rem == 3:
            taken = 2
        elif rem == 2:
            taken = 1
        else:
            taken = 1 if pencils == 1 else random.randint(1, 3)
        print(taken)
    else:
        while True:
            move = input()
            if move not in ("1", "2", "3"):
                print("Possible values: '1', '2' or '3'")
                continue
            taken = int(move)
            if taken > pencils:
                print("Too many pencils were taken")
                continue
            break
    pencils -= taken
    player = "Jack" if player == "John" else "John"

print(f"{player} won!")
