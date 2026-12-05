import random

while True:
    user_action=input("Enter your choice (rock, paper, scissors): ")
    possible_actions=["rock","paper","scissors"]
    comp_action=random.choice(possible_actions)
    print(f"\nYou chose {user_action}, the computer chose {comp_action}.\n")

    if user_action==comp_action:
        print(f"Both players selected {user_action}. It's a tie!")
    elif user_action=="rock":
        if comp_action=="scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose!")
    elif user_action=="paper":
        if comp_action=="rock":
            print("Paper covers rock! You win!")
        else:
            print("Scissors cut paper! You lose!")
    elif user_action=="scissors":
        if comp_action=="paper":
            print("Scissors cut paper! You win!")
        else:
            print("Rock smashes scissors! You lose!")