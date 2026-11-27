count = 1
tot = 0
employee = 8
for employee in range(8):
    salary = int(input(f"Employee {count} , salary :"))
    print(f"Salary of employee {count}: {salary}")

    count += 1
    tot += salary
print(f"Total salary expenses : {tot}")