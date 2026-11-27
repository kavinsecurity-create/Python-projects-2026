data = 20

while data > 0:

    user = int(input("How much data used each time: "))

    if user <= data:
        data -= user
        print(f"Remaining data: {data} GB")

        if data <= 2:
            print("Low data warning!")

    else:
        print("Not enough data available!")
        break
       