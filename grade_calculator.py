def calculate_grade(marks):

    if marks >= 90:
        return "A", "Excellent Work!"
    elif marks >= 80:
        return "B", "Very Good!"
    elif marks >= 70:
        return "C", "Good Job!"
    elif marks >= 60:
        return "D", "Keep Practicing!"
    else:
        return "F", "Try Again!"


name = input("Enter student name: ")

while True:
    try:
        marks = int(input("Enter marks (0-100): "))

        if 0 <= marks <= 100:
            break
        else:
            print("Marks must be 0-100")

    except ValueError:
        print("Invalid input!")

grade, message = calculate_grade(marks)

print("\nRESULT FOR", name.upper())
print("Marks:", marks)
print("Grade:", grade)
print("Message:", message)