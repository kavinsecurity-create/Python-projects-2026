count = 1
tot = 0
avg = 0
students = 10
for student in range(10):

    marks = int(input(f"Enter the student {count}:"))

    count += 1
    tot += marks
    avg = tot / 10
print(f"The Total marks of 10 students : {tot}")
print(f"The average marks of the 10 students : {avg}%")
