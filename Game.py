'''  1 = snake
     0 = gun
    -1 = water'''

# choices input
import random
computer= random.choice([-1,0,1])
your_choice = input("Enter your choice (S = Snake, W = Water, G = Gun): ").upper()

# dictionary maping
values={"S":1, "W":-1, "G":0}
reverse_values = {1: "Snake", -1: "Water", 0: "Gun"}

# validating
if your_choice not in values:
    print("Invalid choice! Please enter S, W, or G.")
    exit()

# conversions
you=values[your_choice]  # convertion your choice coice to no.

print(f"Your Choice = {reverse_values[you]} and Computer's Choice = {reverse_values[computer]} \n")

# Win logic
if((you == 1 and computer == -1) or (you == 0 and computer == 1) or(you == -1 and computer == 0)):
    print("YOU WIN")
elif(computer == you ):
    print("Tie")
else:
    print("Computer WIN")
