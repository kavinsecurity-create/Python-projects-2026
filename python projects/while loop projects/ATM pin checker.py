pin = 1234
while pin == 1234:

  user = int(input("Enter your PIN number :"))

  if user != pin:
     print("Access denied . Try again")
  
  if user == pin :
     print("Access granted!")