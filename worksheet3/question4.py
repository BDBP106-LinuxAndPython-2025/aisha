
studentmarks = {
    "Rahul": {49, 58, 35, 64},
    "Sandeep": {80, 92, 94, 83},
    "Sita": {44, 65, 76, 54}
}


print("Students who scored above 60 is: ")
for student, marks in studentmarks.items():
    above_60_in_all = True

    for mark in marks:
        if mark <= 60:
            above_60_in_all = False
            break

    if above_60_in_all:
        print(student)
