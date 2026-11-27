
status = "running"

while status != "shutdown":

         cpu = int(input("What is the CPU usage :"))
         ram = int(input("What is the RAM usage :"))

         if cpu <= 90 or ram <=90 :
            print("System is normal")

         if cpu > 90:
            print("⚠️ CPU critical")

            status = input("Do you want to continue or shutdown :")

         if ram > 90:
            print("⚠️ RAM critical") 


         if status == "shutdown":
            print("System shutdown")