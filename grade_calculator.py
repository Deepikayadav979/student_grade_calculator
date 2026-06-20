def grade_calculator(marks):

    if marks >= 90:
        return "A", "Excellent!"
    elif marks >= 80:
        return "B", "Very Good!"
    elif marks >= 70:
        return "C", "Good Work!"
    elif marks >= 60:
        return "D", "Need More Practice!"
    else:
        return "F", "Work Harder!"


name = input("Enter Student Name: ")

while True:
    marks = int(input("Enter Marks (0-100): "))

    if marks >= 0 and marks <= 100:
        break
    else:
        print("Please enter marks between 0 and 100")

grade, message = grade_calculator(marks)

print("\n----- RESULT -----")
print("Student Name :", name)
print("Marks :", marks)
print("Grade :", grade)
print("Message :", message)