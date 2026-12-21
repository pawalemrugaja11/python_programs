import matplotlib.pyplot as plt

names = ["Ram", "Sham", "Riya", "Priya"]
marks = [60, 75, 85, 90]

plt.barh(names, marks)
plt.title("Horizontal Bar Chart")
plt.xlabel("Marks")
plt.ylabel("Students")
plt.show()
