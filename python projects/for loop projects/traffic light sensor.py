vehicles = [12, 8, 35, 42, 15, 50, 7]

for vehicle in vehicles:

    if vehicle > 30:
        print(f"{vehicle} Heavy Traffic")
    if vehicle < 10 :
        print(f"{vehicle} Low Traffic")
    else:
        print(f"{vehicle} Normal Traffic")