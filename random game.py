import random
options=("rock", "paper","scissors")

while True:
    outcome=random.choice(options)
    user=input("rock, paper, scissors? \t ").lower()
    print("you chose: \t", user)
    print("computer chose: \t", outcome)
    if user==outcome:
        print("its a tie")
    elif (user=="rock" and outcome=="scissors") or \
        (user=="paper" and outcome=="rock") or \
            (user=="scissors" and outcome=="paper"):
         print("you win")
    else:
        print("you lose")

    again=input("Do you want to play again? y or n \t").lower()
    if again != "y":
        print("thanks for playing!")
        play=False
        break
    else: 
        play=True
    

