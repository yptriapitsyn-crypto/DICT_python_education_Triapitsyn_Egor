import random

def play_game():
words = ['python', 'java', 'javascript', 'php']
secret = random.choice(words)
display = list("-" * len(secret))
guessed = set()
lives = 8

while lives > 0 and "-" in display:
    print()
    print("".join(display))
    letter = input("Input a letter: ")
    if len(letter) != 1:
        print("You should input a single letter")
    elif not ("a" <= letter <= "z"):
        print("Please enter a lowercase English letter")
    elif letter in guessed:
        print("You've already guessed this letter")
    elif letter in secret:
        guessed.add(letter)
        for i in range(len(secret)):
            if secret[i] == letter:
                display[i] = letter
    else:
        guessed.add(letter)
        print("That letter doesn't appear in the word")
        lives -= 1

if "-" not in display:
    print()
    print("".join(display))
    print(f"You guessed the word {secret}!")
    print("You survived!")
else:
    print("You lost!")
print("HANGMAN")
while True:
action = input('Type "play" to play the game, "exit" to quit: ')
if action == "play":
play_game()
elif action == "exit":
break
