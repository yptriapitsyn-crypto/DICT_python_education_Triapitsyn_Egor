cells = [" "] * 9
player = "X"

def print_grid():
print("---------")
for i in range(0, 9, 3):
print(f"| {cells[i]} {cells[i + 1]} {cells[i + 2]} |")
print("---------")

print_grid()

while True:
coords = input("Enter the coordinates: ").split()
if len(coords) != 2 or not (coords[0].isdigit() and coords[1].isdigit()):
print("You should enter numbers!")
continue
r, c = int(coords[0]), int(coords[1])
if not (1 <= r <= 3 and 1 <= c <= 3):
print("Coordinates should be from 1 to 3!")
continue
idx = (r - 1) * 3 + (c - 1)
if cells[idx] != " ":
print("This cell is occupied! Choose another one!")
continue

cells[idx] = player
print_grid()

board = "".join(cells)
lines = [
    board[0:3], board[3:6], board[6:9],
    board[0::3], board[1::3], board[2::3],
    board[0::4], board[2:7:2]
]
if "XXX" in lines:
    print("X wins")
    break
if "OOO" in lines:
    print("O wins")
    break
if " " not in cells:
    print("Draw")
    break

player = "O" if player == "X" else "X"
