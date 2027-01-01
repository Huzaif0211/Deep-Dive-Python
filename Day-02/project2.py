print("Welcome to the tip calculator!\n")

bill = input("What was the total bill: $")
tip = input("What percentage tip would you like to give: 10,15,20: ")

total_with_tip = int(tip) / 100 * float(bill) + float(bill)

people = input("How many people to split the bill: ")

total_bill = total_with_tip / int(people)

print(f"Total amount to pay: ${total_with_tip:.2f}")

print(f"Each person should pay: ${total_bill:.2f}")
