import random
hide=random.randint(1,10)
attempt=0
set=0
take=int(input("How many attempts will you take :"))
while take>attempt:
    guess=input("Enter a guess Number!:")
    attempt+=1
    if guess.strip().lower()=="quit":
        print("number of attempt:",attempt-1)
        print("Visit again! Thank you..")
        break
    guess=int(guess)
    if guess>hide:
        print("You enterd high number!")
    elif guess<hide:
        print("You enterd a low number!")
    else:
        print("congratulations!you won the game and  that number is ",hide)
        print("number of attempts:",attempt)
        set=1
        break
if set==0:
    print("sorry oh you loss the game! try agin")
    print("number attempts finish!")
   
        

