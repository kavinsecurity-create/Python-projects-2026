# pateints = 10
count = 0
accept = "done" 
while accept == "done":

    name = input("Enter your name :")
    print(f"{name} is registered")
    count += 1

    if name == "done":
       print("Registration completed!")
       print(f"Total number of registered patients : {count}")
       break
    


