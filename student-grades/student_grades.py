subjects = []  
for i in range(5):
    subject = input("Enter a subject: ")  
    subjects.append(subject)
    
print(subjects)

for subject in subjects:
    print(subject)

student_grades = {}
for subject in subjects:
    grades = int(input(f"What grade did you get for {subject}? "))
    student_grades[subject] = grades

print(sum(student_grades.values()))
print(sum(student_grades.values()) / len(student_grades.values()))
