import random
hide=random.randint(1,20)
attempt=0
while True:
    num=input("Guess the secreat number between 1 and 20 : ")
    
    attempt+=1
    #if num.lower()!="quit":
       # print("Invalid character!")
    if num.lower()=="quit":
        print("number of attempts:",attempt-1)
        print("Thank you! visit again")
        break
    
    elif int(num)==hide:
        print("congratulations! you won the game and number is ",hide)
        print("Number of attempts:",attempt)
        break
    elif int(num)>hide:
        print("you Enterd a  high number!")
    elif int(num)<hide:
        print("you enetrd a low number!")
    elif num.lower()!="quit":
        print("Invalid character!")
    
        
        
