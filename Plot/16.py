import matplotlib.pyplot as plt

students = ["A", "B", "C", "D"]
marks = [60, 80, 70, 90]

plt.barh(students, marks)
plt.title("Horizontal Bar Chart")
plt.show()
