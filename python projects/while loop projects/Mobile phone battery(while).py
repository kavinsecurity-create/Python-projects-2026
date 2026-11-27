battery = 100

while battery > 0:

    user_phone = int(input("Enter your battery percentage :"))

    battery -= user_phone
    print(f"Remaining battery % is : {battery}%")

    if battery == 0:
        print("Phone switched off!")