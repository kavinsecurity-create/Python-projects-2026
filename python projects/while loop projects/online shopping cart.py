stop = "no"
total = 0
while stop == "no":

    user = input("Do you wannt to add another item? (yes/no):")

    if user == "yes":
        item_price = int(input("Enter the item price :"))

        total += item_price 

    if  user == "no":
        break
print(f"Total : Rs.{total}")    

