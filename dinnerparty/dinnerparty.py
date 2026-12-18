import random

n = int(input("Enter the number of friends joining (including you):\n"))
if n <= 0:
    print("\nNo one is joining for the party")
else:
    print("\nEnter the name of every friend (including you), each on a new line:")
    friends = {}
    for _ in range(n):
        name = input()
        friends[name] = 0
    total = float(input("\nEnter the total amount:\n"))
    choice = input('\nDo you want to use the "Who is lucky?" feature? Write Yes/No:\n')
    if choice == "Yes":
        lucky = random.choice(list(friends.keys()))
        print(f"\n{lucky} is the lucky one!")
        share = round(total / (n - 1), 2)
        for name in friends:
            friends[name] = 0 if name == lucky else share
    else:
        print("\nNo one is going to be lucky")
        share = round(total / n, 2)
        for name in friends:
            friends[name] = share
    print()
    print(friends)
