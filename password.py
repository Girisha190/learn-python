password=input("Enter your password:")
conform_password=input("Enter again for conform:")
set=0
if password==conform_password:
    print("Reset or Set password sussufully")
    set=1
else:
    print("you Enter a wrong pin! ")
if set==1:
    pin=input("Enter your pin:")
    if pin==password:
        print("you can withdraw your amount!")
        print("Thank you")
    else:
        print("password is incorrect! please try again!")

