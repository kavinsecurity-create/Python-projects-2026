# classrooms - 3  ,  students - 4
count = 1
tot = 0
for classroom in range(1 , 4):
    print(f"Classroom {classroom}")

    for student in range(1 , 5):
        mark = int(input(f"Student {student} mark :"))
        
        
        tot += mark
    print(f"Total marks of each classroom : {tot}")