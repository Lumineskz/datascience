# WAP to ask:
# 1. No of students n
# 2. Ask marks in math, science, english for those n studnets along with name
# 3. Save marks of student in a file in following format:
# Dipesh, 50, 60, 50, 160

# Output path for the  file
output_path = 'C:/Users/Lumi/Documents/DataScience/filehandling/next_file.txt'

# 1. Ask for the number of students (n)
n = int(input("Enter number of students:"))

students = [] 
for i in range(1, n + 1):
    print(f"\n--- Student {i} ---")
    name = input("Enter name: ")
    math = int(input("Enter Math marks: "))
    science = int(input("Enter Science marks: "))
    english = int(input("Enter English marks: "))

    students.append([name, math, science, english])
print(students)

# 3. Append all student records to the file in format: Name, Math, Science, English, Total
with open(output_path, "a") as f:
    for record in students:
        name, math, science, english = record
        total = math + science + english
        f.write(f"{name}, {math}, {science}, {english}, {total}\n")

print(f"\nAppended {n} student record(s) to {output_path}")