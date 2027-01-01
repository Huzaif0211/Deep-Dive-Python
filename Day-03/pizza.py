print("Welcome to Python Pizza Deliveries")

size = input("What size of pizza do you want S, M, L: ")
pepperoni = input("Do you want to add pepperoni Y or N: ")
extra_cheese = input("Do you need extra cheese Y or N: ")

rate = 0

if size == "S":
    rate = 250
    if pepperoni == "Y":
        rate += 20
    if extra_cheese == "Y":
        rate += 30
elif size == "M":
    rate = 350
    if pepperoni == "Y":
        rate += 20
    if extra_cheese == "Y":
        rate += 30
elif size == "L":
    rate = 450
    if pepperoni == "Y":
        rate += 20
    if extra_cheese == "Y":
        rate += 30

total_bill = rate

print(f"Your total bill is: {total_bill}")
