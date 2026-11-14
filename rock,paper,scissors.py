import random
import time
user = input("choose(rock, paper, scissors):")
computer = random.choice(["rock" , "paper" ,"scissors"])
print("computer choose :" , computer)
if user == computer:
    print("it is a tie!") 
elif user == "rock" and computer == "scissors":
    print("you win!")
elif user == "paper" and computer == "rock":
    print("you win!")
elif user == "scissors" and computer == "paper":
    print("you win!")
else:
    print("computer win!")