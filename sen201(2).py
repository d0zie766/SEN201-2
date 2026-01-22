print("STUDENT GRADE CALCULATOR\n")

name = input("Enter student name: ")

scores = []
for i in range(5):
    score = float(input(f"Enter score {i + 1}: "))
    scores.append(score)

total = sum(scores)
average = total / len(scores)

if average >= 70:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 50:
    grade = "C"
elif average >= 45:
    grade = "D"
elif average >= 40:
    grade = "E"
else:
    grade = "F"

print("\n---------------------------")
print("STUDENT RESULT")
print("---------------------------")
print("Name:", name)
print("Total Score:", total)
print("Average Score:", round(average, 2))
print("Grade:", grade)
print("---------------------------")
