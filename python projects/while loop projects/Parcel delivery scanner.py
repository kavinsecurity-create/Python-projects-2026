parcel_id = ["P001" , "P002" , "P003" , "P004"]
id = "stop"
count = 0

while parcel_id == ["P001" , "P002" , "P003" , "P004"]  :

    p_id = input("Enter your parcel id :")


    if p_id == "stop":
        print("Scanning stop")
        break

    if p_id in parcel_id :
        print(f"{p_id} Parcel accepted") 
        count += 1
    
    if p_id not in  parcel_id:
        print(f"{p_id} Invalid Parcel ID")
print(f"Number of parcels scanned successfully : {count}")

    

   










 #if p_id == parcel_id :
  #      print("Parcel accepted")
  #      count += 1
  #      print(f"Number of parcels scanned successfully : {count}"

   #     if p_id == "stop":
   #     print("scanning stopped")
   # break 