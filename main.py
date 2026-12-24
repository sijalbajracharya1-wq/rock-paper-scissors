import random
gen=random.choice(["paper","scissors","rock"])
hum=input("Choose (paper,scissors,rock):").lower()


if(hum==gen):
    print("tie")

elif(hum=="paper" and gen=="scissors"):
    print("You lose")

elif(hum=="paper" and gen=="rock"):
    print("You win")


elif(hum=="rock" and gen=="paper"):
    print("You lose")


elif(hum=="rock" and gen=="scissors"):
    print("You win")

elif(hum=="scissors" and gen=="paper"):
    print("You win")

elif(hum=="scissors" and gen=="rock"):
    print("You lose")

else:
    print("Invalid choice")
