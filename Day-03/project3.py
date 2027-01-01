print("Welcome to the Treasure Island\nYour mission is to find the treasure")

direction = input("You are at a cross road. Where do you want to go?\nChoose a direction to go R for RIGHT L for LEFT: ").lower()

if direction == "r":
    print("Game Over!")

elif direction == "l":
    decision1 = input("You have come to a lake. There is an island in the middle of lake\nType 'wait' to wait for a boat. Type 'swim' to swim across: ").lower()
   
    if decision1 == "wait":
        decision2 = input("You arrived at the island unharmed. There is a house with 3 doors\nOne Red, One Yellow, One Blue. Which color do you choose: ").lower()

        if decision2 == "red" or decision2 == "blue":
            print("Game Over!")

        elif decision2 == "yellow":
            print("You win")
            
        else:
            print("Invalid choice")    

    elif decision1 == "swim":
        print("Game Over!")

    else:
        print("Invalid choice")
else:
    print("Game Over!")