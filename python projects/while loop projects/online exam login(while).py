correct_username = "student"
correct_password = "exam123"
#correct_username as cu and correct password as cp
attempts = 0 
while attempts < 3:

    st_username = input("Enter your student username :")
    st_password = input("Enter your student password :")

    attempts += 1

    if st_username == correct_username and st_password == correct_password:
        print("Exam access granted!!")
    
    else:

        print("Both username and passowrd incorrect. Try again")


    if attempts == 3:
        print("Account locked *You attempt maximum attempts*")
        break 

