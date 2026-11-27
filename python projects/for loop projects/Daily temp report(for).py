# record temperature for 7 days.
avg = 0
tot = 0
count = 1
highest = 0
for temp in range(7):
    temperature = int(input("Enter the temp at each day :"))
    print(f"Temperature at day {count} :{temperature}°C")
    count += 1
     
    tot += temperature

    if temperature > highest:
        highest = temperature
    avg = tot / 7
    
print(f"The highest temperature is : {highest}°C")
print(f"The average temperature : {round(avg , 2)}°C")

