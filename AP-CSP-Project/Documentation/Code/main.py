subjects=[]
grades=[]

# other subjects and grades inputted from the user 
while True:
    subject = input("Enter an AP subject (or type 'done' to finish): ")
    if subject.lower() == 'done':
        break
    grade = int(input(f"Enter the grade for {subject}: ( 1 - 5) "))
    if grade < 1 or grade > 5:
        print("Invalid grade. Please enter a grade between 1 and 5.")
        continue
    subjects.append(subject)
    grades.append(grade)

def calculate_average(subjects, grades):
    total_points = 0
    total_subjects = len(subjects)


#iteration and list
    for i in range(total_subjects):
        print(f"Subject: {subjects[i]}, Grade: {grades[i]}")
        total_points += grades[i]
    
    #selection
    average = total_points / total_subjects
    if average >= 4.0:
        print("Congratulations! You have an excellent average.")
    elif average >= 3.0:
        print("nice performance! You have a good average.")
    else:
        print("You need to work harder! Your average is low compared to your peers.")
    return average

if len(subjects) == 0:
    print("No subjects entered. Cannot calculate average.")
#Procedure call
else:
    average = calculate_average(subjects, grades)
    print(f"Your average is: {average}")
