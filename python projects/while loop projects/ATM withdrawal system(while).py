balance = 50000

while balance > 0:

    user_amount = int(input("Enter the amount to withdraw :"))

    if balance > user_amount :
        balance -= user_amount
        #print(f"Balance : Rs.{balance}")
        
    else:
        print("Insufficient balance")

    if user_amount == 0:
           print(f"final account balance : Rs.{balance}")
           break
   #print(f"final account balance : Rs.{balance}")