students = [
    {"name": "Lara",  "age": 23, "track": "AI",   "hours_studied": 40, "scores": [85, 90, 78]},
    {"name": "Omar",  "age": 31, "track": "Data", "hours_studied": 12, "scores": [60, 55, 70]},
    {"name": "Rim",   "age": 27, "track": "AI",   "hours_studied": 55, "scores": [95, 88, 92]},
    {"name": "Karim", "age": 19, "track": "Web",  "hours_studied": 8,  "scores": [50, 65, 40]},
    {"name": "Nour",  "age": 25, "track": "AI",   "hours_studied": 30, "scores": [75, 80, 85]},
    {"name": "Sami",  "age": 35, "track": "Data", "hours_studied": 48, "scores": [88, 91, 79]},
]

# Part 1: Exploring the Data (Accessing Nested Structures)

# 1. Print the name of the first student and the name of the last student.
# 2. Print Rim's scores. (Find her record, then access the `scores` key.)
# 3. Loop through all students and print one line per student: `Lara is 23 years old and studies AI`.


# Part 2: Filtering (The most common data operation)

# 4. Use a loop to build a new list containing only the students in the  AI track. Print how many there are.
# 5. Now do the same thing with a list comprehension in a single line. Confirm you get the same result.
# 6. Build a list of the **names** of all students who studied more than 30 hours.
# 7. Build a list of students who are older than 24 AND in the AI track. (Combining conditions is everyday work.)


# Part 3: Aggregating (turning many records into one number)
# 8. Calculate the average age of all students.
# 9. Calculate the total hours studied across the whole cohort.
# 10. Find the student who studied the most hours. Print their name and hours. (Hint: loop and track the max as you go.)
# 11. For each student, their final grade is the average of their `scores`. Print each student's name and their final grade, rounded to 1 decimal.

first_student_name = students[0]["name"]
last_student_name = students[-1]["name"]

ai_track_students = []
students_studied_more_than_30_hours = []
students_older_than_24_and_in_ai_track = []
total_student_ages = 0
total_hours_studied = 0
max_hours_studied = students[0]["hours_studied"]
student_studied_most_hours = ''
enrollments_in_tracks = {}
 
print(f'The first student name is: {first_student_name}')
print(f"The last student name is: {last_student_name}")


for student in students:
    
    student_name = student["name"]
    student_age = student["age"]
    student_track = student["track"]
    student_scores = student["scores"]
    hours_studied_by_student = student["hours_studied"]
    
    if student_name.lower() == "rim":
        print(f"Rim Scores are: {student_scores}")
        
    if (student_track.lower() == 'ai'):
        ai_track_students.append(student)
        
    if (hours_studied_by_student > 30):
        students_studied_more_than_30_hours.append(student)
        
    if (student_track.lower() == 'ai' and student_age > 24):
        students_older_than_24_and_in_ai_track.append(student)
        
    if (hours_studied_by_student >= max_hours_studied):
        max_hours_studied = hours_studied_by_student
        student_studied_most_hours = student_name
        
    print(f"{student_name} is {student_age} years old and studies {student_track}")
    
    enrollments_in_tracks[student_track.lower()] = int(enrollments_in_tracks.get(student_track.lower(), 0))+1
    total_student_ages += student_age
    total_hours_studied += hours_studied_by_student
    
    student_total_grades = 0
    for grade in student_scores:
        student_total_grades += grade
        
    student_average_grade = student_total_grades / len(student_scores)
    
    student["average_grade"] = format(student_average_grade, ".2f")
    print(f"The final average grade for {student_name} is: {student_average_grade:.1f}")
        
    
# print(f'The students enrolling in the AI track are: {len(ai_track_students)}')
# print(ai_track_students)

# print(f"The list of students who studied more than 30 hours are: {students_studied_more_than_30_hours}")
# print(f'students who are older than 24 and studies Ai are {students_older_than_24_and_in_ai_track}')

print(f"The average age of all students is {(total_student_ages/len(students)):.1f}")
print(f"The total hours studied for across the whole cohort is {total_hours_studied} hours")
print(f"The student who studied the most hours is: {student_studied_most_hours}, he/she studied {max_hours_studied} hours (Max hours)")
# # Using List Comprehension to get the same List

print("Using list Comprehension:")

students_in_ai_track = [student for student in students if student["track"].lower() == "ai"]
print(f"The number of students enrolled in the Ai track are: {len(students_in_ai_track)}")


students_studied_more_than_30_hours = [student for student in students if student["hours_studied"] > 30]
print(f"The number of students who studied more than 30 hours are: {students_studied_more_than_30_hours}")

students_older_than_24_and_studying_ai = [student for student in students if student["age"] > 24 and student["track"].lower() == 'ai']
print(students_older_than_24_and_studying_ai)

print("Tracks Enrollments:")
print(enrollments_in_tracks)
# # examples:
# pairs = [(x, y) for x in [1, 2] for y in ['a', 'b']]

# # flattening 2D List:
# matrix = [[1, 2, 3], [4, 5, 6]]
# flat = [num for row in matrix for num in row]
# # Result: [1, 2, 3, 4, 5, 6]

# # comprehension inside Comprehension:
# matrix = [[1, 2, 3], [4, 5, 6]]
# doubled = [[num * 2 for num in row] for row in matrix]
# # Result: [[2, 4, 6], [8, 10, 12]]


# Goal	Syntax Pattern	Output Shape
# Combine or flatten	[expr for a in outer for b in inner]	Flat 1D list
# Keep grid/matrix shape	[[expr for b in inner] for a in outer]	Nested 2D list


# Part 4: Transforming (reshaping data into something new)
# 12. Write a list comprehension that produces a new list of dictionaries, each with only two keys: `name` and `average_score`. This is exactly how you'd prepare data for a report or a model.
# 13. Build a dictionary that maps each track to the number of students in it, like `{"AI": 3, "Data": 2, "Web": 1}`.
# 14. Create a set of all the unique tracks in the dataset. Explain in a comment why a set is the right tool here instead of a list.

name_and_average_score = [{"name":student["name"], "student_average": student["average_grade"]} for student in students]
print("Students names and average grades:")
print(name_and_average_score)


possible_unique_tracks = set()

for student in students:
    student_track = student["track"].lower()
    possible_unique_tracks.add(student_track)
    
print("The all possible unique tracks are:")
print(possible_unique_tracks)


# Part 5 : Reusable Functions (don't repeat yourself)
# 15. Write a function `filter_by_track(students, track)` that returns 
# all students in a given track. Test it with `"AI"` and `"Data"`.
# 16. Write a function `average_score(student)` that takes one student 
# dictionary and returns their average score. (Use the function from #16 inside it — functions calling functions.)
# 17. Write a function `top_student(students)` that returns the name of 
# the student with the highest average score. (Use the function from 
# 18. Write a function `summary(students)` that returns a dictionary with three 
# keys: `total_students`, `average_age`, and `tracks` (the set of unique tracks). One function, full overview.

# 15
def filter_by_track(students, track):
    filtered_by_track = []
    
    for student in students:
        student_track = student["track"].lower()
        if (track.lower() == student_track):
            filtered_by_track.append(student)
            
    return filtered_by_track

filter_students = filter_by_track(students, 'ai')

print("\nStudents enrolled in AI Track are:")
print('-------------------------------------------')
for student in filter_students:
    print(f"{student["name"]} is enrolled in {student["track"]}")
    
filter_students = filter_by_track(students, 'Web')

print("\nStudents enrolled in Web Track are:")
print('-------------------------------------------')
for student in filter_students:
    print(f"{student["name"]} is enrolled in {student["track"]}")
    
filter_students = filter_by_track(students, 'DaTa')

print("\nStudents enrolled in Data Track are:")
print('-------------------------------------------')
for student in filter_students:
    print(f"{student["name"]} is enrolled in {student["track"]}")
    
    
# 16

def average_score(student):
    scores = student["scores"]
    
    total_scores = 0
    for grade in scores:
        total_scores += grade
        
    average_score = total_scores / len(scores)
    return average_score

first_student = students[0]
student_average = average_score(first_student)

print(f"{first_student["name"]}'s average score is: {student_average:.2f}")
print("--------------------------------------------------------------")
        
first_student = students[1]
student_average = average_score(first_student)

print(f"{first_student["name"]}'s average score is: {student_average:.2f}")
print("--------------------------------------------------------------")
        
first_student = students[3]
student_average = average_score(first_student)

print(f"{first_student["name"]}'s average score is: {student_average:.2f}")
print("--------------------------------------------------------------")
        
# 17

def top_student(students):
    
    student_highest_average = 0
    student_highest_average_name = ''
    
    for student in students:
        student_average = average_score(student)
        
        if (student_average > student_highest_average):
            student_highest_average = student_average
            student_highest_average_name = student["name"]
            
    return student_highest_average, student_highest_average_name

student_highest_average, student_name_with_highest_average  = top_student(students)
print(f"The student with the highest average score is: {student_name_with_highest_average} with score: {student_highest_average:.2f}")

# 18

def summary(students):
    
    total_students = 0
    all_student_ages = 0;
    unique_tracks = set()
    
    format_dictionary = {}
    
    for student in students:
        student_age = student["age"]
        
        total_students += 1
        all_student_ages += student["age"]
        unique_tracks.add(student["track"].lower())
        
    average__student_age = all_student_ages/total_students
    format_dictionary["total students"] = total_students
    format_dictionary["average age"] =  average__student_age
    format_dictionary["unique_tracks"] = unique_tracks
    
    return format_dictionary

students_summary = summary(students)
print("The summary of the students is:")
print(students_summary)

# Bonus - Mini Data PipeLine
# 19

def report(students, min_hours):
    
    modified_list = []
    filtered_min_hours_students = list(filter(lambda student: student["hours_studied"] >= min_hours, students))
    print(filtered_min_hours_students)
    
    for student in filtered_min_hours_students:
        new_dict = {}
        
        student_total_sum = sum(student["scores"])
        student_average = student_total_sum/len(student["scores"])
    
        new_dict["name"] = student["name"]
        new_dict["average_score"] = float(student_average)
        
        modified_list.append(new_dict)
    
    sorted_list = sorted(modified_list, key=lambda student: student["average_score"], reverse=True)
    print(sorted_list)
    return sorted_list
    
print(report(students, 40))