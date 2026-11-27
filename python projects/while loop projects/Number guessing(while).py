secret_number = 25

while secret_number == 25:

  guess = int(input("Enter a number to guess :"))

  if guess > secret_number :
    print("Too Highh!!!")

  if guess < secret_number:
    print("Too Lowww!!!")

  if guess == secret_number:
    print("Congratulations. You won!!!")