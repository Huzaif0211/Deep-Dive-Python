import random

alphabets = [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "G",
    "H",
    "I",
    "J",
    "K",
    "L",
    "M",
    "N",
    "O",
    "P",
    "Q",
    "R",
    "S",
    "T",
    "U",
    "V",
    "W",
    "X",
    "Y",
    "Z",
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
]
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
symbols = ["!", "@", "#", "$", "%", "*", "&"]
combined = ""

print("Welcome to the pyPassword Generator!")
alpha_choice = int(input("Enter how many alphabets you want to add to your password: "))
num_choice = int(input("Enter how many numbers you want to add to your password: "))
symb_choice = int(input("Enter how many symbols you want to add to your password: "))

for i in range(alpha_choice):
    combined += random.choice(alphabets)

for i in range(num_choice):
    combined += str(random.choice(numbers))

for i in range(symb_choice):
    combined += str(random.choice(symbols))

combined = list(combined)
random.shuffle(combined)
combined = "".join(combined)

print("Your password is: " + combined)
