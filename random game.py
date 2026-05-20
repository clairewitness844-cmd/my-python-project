import random
options=("rock", "paper","scissors")
user=input("rock, paper, scissors")
outcome=random.choice(options)
print("you chose:", user)
if user==outcome:
    print("its a tie")
elif (user=="rock" and outcome=="scissors") or \
    (user=="paper" and outcome=="rock") or \
    (user=="scissors" and outcome=="paper"):
    print("you win")
else:
    print("you lose")
    