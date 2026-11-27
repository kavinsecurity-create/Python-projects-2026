# 4 computer labs, each containing 6 computers.
count = 1
for labs in range(1 , 5):
    print(f"Computer lab {labs}")

    for computers in range(1 , 7):
        user = input(f"Is the Computer {computers} (online or offline):")
        com_status = "online"
        if com_status =="online":
          count += 1
    print(f"No.of computers online : {count} in the computer lab {labs}")

   
    