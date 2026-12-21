print("New user!")
set=0
while set==0:
    name=input("Enter username:")
    password=input("Enter your password:")
    match_password=input("Enter again for conform:")

    if password==match_password:

        print("Reset or Set password sussufully")
        set=1
        print("now you can login with your username and password")
    else:
        print("you Enter a wrong pin! please try again!")

while set==1:
    username=input("Enter your username:")
    pin=input("Enter your password:")
    if username==name and pin==password:
        print("you can withdraw your amount!")
        print("Thank you")
        set=0
    else:
        print("username or password is incorrect! please try again!")
         
    

    

