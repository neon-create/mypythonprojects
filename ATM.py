print("Welcome to the ATM")
def password_checker(password):
      
   if len(password) >= 8:
      print (f"Access granted\n You have $10000 in your account ")
   else:
      print ("Wrong password \nPassword must be atleast 8 characters long")
      quit()

password_checker(input("Enter your password(Password must be 8 characters long): "))


action = ((input("What do you want to do today? \n withdraw \n transfer \n check balance \n")))

if action == "withdraw":
   if int(input("Enter amount you want to withdraw: $")) <= 10000:
      if len(input("Enter your 4 digits pin: ")) == 4:
         print("Withdrawal Successful")
      else:
         print("Incorrect Pin")
   else:
      print("Insufficient Balance")
elif action == "transfer":
   if int(input("Enter amount you want to transfer: $")) <= 10000:
      print(input("Enter account details: "))
      if len(input("Enter your 4 digits pin: ")) == 4:
         print("Transfer successful")
      else:
         print("Incorrect pin")
   else:
      print("Insufficient Balance")
elif action == "check balance":
   if len(input("Enter your 4 digits pin: ")) == 4:
      print("You have $10000 left in your account")
   else:
      print("Incorrect Password")

    










