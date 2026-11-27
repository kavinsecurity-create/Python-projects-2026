# electricity usage for 12 houses
count = 1
tot = 0
for electricity in range(12):
    consump = int(input("Enter your house electricity consumption in units :"))
    print(f"House {count} electricity consumption :{consump}units")
    count += 1
    tot += consump
    if consump > 100 :
        print("High consumption")
    else:
        print("Normal consumption")
print(f"Total units consumed by every house : {tot}units")