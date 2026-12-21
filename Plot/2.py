import matplotlib.pyplot as plt

students = ["A", "B", "C", "D"]
marks = [70, 85, 60, 90]

plt.bar(students, marks)
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()
