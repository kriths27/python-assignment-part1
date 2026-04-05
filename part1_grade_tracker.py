# Student Grade Tracker
# I have created this script to implements all the below 4 tasks:
#  1. Data Parsing & Profile Cleaning
#  2. Marks Analysis Using Loops & Conditionals
#  3. Class Performance Summary
#  4. String Manipulation Utility
# ============================================


# Task 1 — Data Parsing & Profile Cleaning


raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

print("\n=== Task 1: Data Parsing & Profile Cleaning ===\n")

cleaned_students = []

for student in raw_students:
    # Cleans the name i.e., strip spaces and convert to Title Case
    name = student["name"].strip().title()
    # Converts roll to integer
    roll = int(student["roll"])
    # Converts marks string to list of integers
    marks = [int(x) for x in student["marks_str"].split(", ")]

    # Validates the name: all words alphabetic
    valid = all(word.isalpha() for word in name.split())
    validity = "✓ Valid name" if valid else "✗ Invalid name"

    # Stores cleaned profile
    cleaned_students.append({"name": name, "roll": roll, "marks": marks})

    # Prints profile card
    print("================================")
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print(validity)
    print("================================")

# Special print for roll 103
for student in cleaned_students:
    if student["roll"] == 103:
        print("\nRoll 103 Name Variations:")
        print(student["name"].upper())
        print(student["name"].lower())


# Task 2 — Marks Analysis Using Loops & Conditionals


print("\n=== Task 2: Marks Analysis ===\n")

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

# Grade scheme function
def grade(m):
    if 90 <= m <= 100: return "A+"
    elif 80 <= m <= 89: return "A"
    elif 70 <= m <= 79: return "B"
    elif 60 <= m <= 69: return "C"
    else: return "F"

# Print subject-wise grades
for subj, mark in zip(subjects, marks):
    print(f"{subj}: {mark} → {grade(mark)}")

# Calculations
total = sum(marks)
avg = round(total / len(marks), 2)
highest = max(zip(subjects, marks), key=lambda x: x[1])
lowest = min(zip(subjects, marks), key=lambda x: x[1])

print(f"\nTotal Marks: {total}")
print(f"Average Marks: {avg}")
print(f"Highest: {highest[0]} ({highest[1]})")
print(f"Lowest: {lowest[0]} ({lowest[1]})")

# Marks-entry system (interactive)
print("\n--- Marks Entry System ---")
new_subjects = []
new_marks = []

while True:
    subj = input("Enter subject name (or 'done' to stop): ")
    if subj.lower() == "done":
        break
    try:
        mark = int(input(f"Enter marks for {subj}: "))
        if 0 <= mark <= 100:
            new_subjects.append(subj)
            new_marks.append(mark)
        else:
            print("⚠ Marks must be between 0 and 100.")
    except ValueError:
        print("⚠ Invalid input. Please enter a number.")

print(f"\nNew subjects added: {len(new_subjects)}")
updated_avg = round((sum(marks) + sum(new_marks)) / (len(marks) + len(new_marks)), 2)
print(f"Updated Average: {updated_avg}")


# Task 3 — Class Performance Summary


print("\n=== Task 3: Class Performance Summary ===\n")

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

report = []
for name, marks in class_data:
    avg = round(sum(marks) / len(marks), 2)
    status = "Pass" if avg >= 60 else "Fail"
    report.append((name, avg, status))

print("Name              | Average | Status")
print("----------------------------------------")
for name, avg, status in report:
    print(f"{name:<16} | {avg:7.2f} | {status}")

# Summary
passed = sum(1 for _, _, status in report if status == "Pass")
failed = len(report) - passed
topper = max(report, key=lambda x: x[1])
class_avg = round(sum(avg for _, avg, _ in report) / len(report), 2)

print(f"\nPassed: {passed}, Failed: {failed}")
print(f"Topper: {topper[0]} ({topper[1]})")
print(f"Class Average: {class_avg}")


# Task 4 — String Manipulation Utility


print("\n=== Task 4: String Manipulation Utility ===\n")

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Step 1: Strips whitespace
clean_essay = essay.strip().lower()
print("Clean Essay:", clean_essay)

# Step 2: Title Case
print("\nTitle Case:", clean_essay.title())

# Step 3: Counst 'python'
print("\nPython count:", clean_essay.count("python"))

# Step 4: Replaces with emoji
print("\nReplaced:", clean_essay.replace("python", "Python 🐍"))

# Step 5: Split into sentences
sentences = clean_essay.split(". ")
print("\nSentences List:", sentences)

# Step 6: Print number sentences
print("\nNumbered Sentences:")
for i, s in enumerate(sentences, 1):
    if not s.endswith("."):
        s += "."
    print(f"{i}. {s}")
