budget = 10000

while budget > 0:

     item = int(input("Enter price of an item :"))

     budget -= item
     print(f"Remaning budget :rs.{budget}")

     if budget == 0:
      print("Insufficient balance for the next purchase") 