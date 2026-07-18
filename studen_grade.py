marks = int(input("Enter student marks: "))
if marks>=95:
    grade = "O"
elif marks>= 90:
    grade= "A"
elif marks>= 75:
    grade = "B"
elif marks>= 60:
    grade = "C"
elif marks>= 50:
    grade = "D"
else:
    grade = "Fail"
print(f"Student Grade is {grade}")
