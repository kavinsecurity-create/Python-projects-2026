attempts = 1
status = "success"

while status == "success":
    server = input("Enter the connection status(success or failed):")

    attempts += 1

    if server == "success":
        print("Conncetion successful")
        break

    else:
        print("wait for the next attempt")


    if attempts > 5 :
        print("Server unavailable")
print(f"Number of failed occured : {attempts}")