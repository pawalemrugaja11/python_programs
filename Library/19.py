import csv

with open("student.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Age", "Course"])
    writer.writerow(["Rahul", 22, "MCA"])
    writer.writerow(["Priya", 21, "BCA"])

print("CSV file created successfully")
