student=[
    ("Hashir",19,"BSAI"),
    ("Ali",18,"BSAI"),
    ("Aniqa",16,"BSAI")
]
marks={
    "Hashir":[74,87,77],
    "Ali":[67,88,45],
    "Aniqa":[88,98,66]
}
print("Student report")
for name,age,dept in student:
    student_marks=marks[name]
    avg=sum(student_marks)/len(student_marks)
    print(f"Name: {name} | Age: {age} | Dept: {dept} | Avg: {avg:.1f}")