student_name = input("Enter your name: ")
student_age = int(input("Enter your age: "))
student_math_grade = float(input("Enter your Math grade: "))
student_english_grade = float(input("Enter your English grade: "))
student_sciemce_grade = float(input("Enter your Science grade: "))

student_average_grade = (student_math_grade + student_english_grade + student_sciemce_grade) / 3

print('--- Student Report ---')

print(f"Student Name: {student_name}")
print(f"Math: {student_math_grade}")
print(f"English: {student_english_grade}")
print(f"Science: {student_sciemce_grade}")
print(f"Average: {student_average_grade:.2f}")
print(f"Your age next year will be {student_age+1}")