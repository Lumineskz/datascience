import random

val_list = ["rock","paper","scissor"]
print(random.random()) # Print random number between 0 and 1

print("Enter rock, paper or scissor")
choice = input("Enter:")
ai_choice = random.choice(val_list)

if(ai_choice==choice):
    print("Draw!")
    print(ai_choice)
elif(ai_choice=="rock" and choice=="scissor") or (ai_choice=="scissor" and choice=="paper") or (ai_choice=='paper' and choice=="rock"):
    print("You lose!")
    print("AI picked",ai_choice)
elif (ai_choice=="rock" and choice=="paper") or (ai_choice=="scissor" and choice=="rock") or (ai_choice=='paper' and choice=="scissor"):
    print("You win!")
    print(ai_choice)
else:
    print("Invalid choice")
