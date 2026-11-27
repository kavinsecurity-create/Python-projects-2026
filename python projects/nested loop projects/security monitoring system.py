# 3 servers, and each server records 4 security events.
event_type =  "suspicious"
count = 0
for servers in range(1 , 4):
    print(f"Server {servers}")

    for records in range(1 , 5):
        event = input(f"Event type {servers} (normal or suspicious) : ")

        if event_type == "suspicious":
            count +=1
        print(f"No.of suspicious events in Server {servers} :{count}")
    print(f"Final suspicious event count : {count}")

        
