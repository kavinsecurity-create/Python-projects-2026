attempts = 0 
con = "fail"
while con == "fail" :

    connection = input("Enter the your current connection :")
    
    attempts += 1

    if connection == "success":
        print("Connection Success")
        break
    

    if attempts >= 5:
        print("Your connection is locked ")
        break