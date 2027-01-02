balance = 5000
pin = 1010

decision1 = int(input("Enter the PIN: "))
if decision1 == pin:
    decision2 = input("Check balance\nWithdraw money\nDeposit money: ").lower()
    if decision2 == "check balance":
        print(f"Current balance is: {balance}")
    elif decision2 == "withdraw money":
        amount = int(input("How much money do you want to withdraw: "))

        if amount <= 0:
            print("Enter a valid amount")
        elif amount > balance:
            print("Insufficient Balance")
        else:
            balance -= amount
            print(f"Current balance is: {balance}")

    elif decision2 == "deposit money":
        amount1 = int(input("How much money you want to deposit: "))

        if amount1 <= 0:
            print("Enter a valid amount")
        else:
            balance += amount1
            print(f"Current balance is: {balance}")

    else:
        print("Invalid Choice")

else:
    print("Access Denied")
