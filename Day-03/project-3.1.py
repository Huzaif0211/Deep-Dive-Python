print("Welcome to the Haunted House!\nYour mission is to escape alive.\n")

decision1 = input(
    "You are standing outside a haunted house.\nDo you want to ENTER or RUN? :"
).lower()

if decision1 == "enter":
    decision2 = input(
        "\nYou entered the house \nYou see two doors: LEFT and RIGHT.\nWhich one do you choose?: "
    ).lower()
    if decision2 == "left":
        decision3 = input(
            "\nYou entered a mysterious room.\nThere is a chest and a window.\nDo you want to OPEN the chest or ESCAPE through the window?: "
        ).lower()
        if decision3 == "open":
            decision4 = input(
                "\nYou opened the chest!\nInside, you find two keys: GOLD and SILVER.\nWhich key do you take?: "
            ).lower()
            if decision4 == "gold":
                print("You Win!")
            elif decision4 == "silver":
                print("Game Over!")
            else:
                print("Invalid Choice")
        elif decision3 == "escape":
            print("Game Over!")
        else:
            print("Invalid Choice")

    elif decision2 == "right":
        print("Game Over!")

    else:
        print("Invalid Choice")
elif decision1 == "run":
    print("Game Over!")
else:
    print("Invalid Choice")
