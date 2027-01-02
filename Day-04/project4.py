import random

choices = ["Rock", "Paper", "Scissors"]

print("Welcome to Rock, Paper, Scissors!\nLet's play!")

user_choice = input("Choose your weapon: Rock, Paper, or Scissors?: ").lower()

computer = random.choice(choices).lower()

print("You choose: " + user_choice + "\n" + "Computer chooses: " + computer)

if user_choice == "rock" and computer == "scissors":
    print("Congratulations! You win!")
elif user_choice == "paper" and computer == "rock":
    print("Congratulations! You win!")
elif user_choice == "scissors" and computer == "paper":
    print("Congratulations! You win!")
elif user_choice == "rock" and computer == "paper":
    print("Sorry! You lose!")
elif user_choice == "paper" and computer == "scissors":
    print("Sorry! You lose!")
elif user_choice == "scissors" and computer == "rock":
    print("Sorry! You lose!")
elif user_choice == computer:
    print("It's a draw!")
else:
    print("Invalid choice! Please choose Rock, Paper, or Scissors.")
