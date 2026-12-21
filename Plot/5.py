import matplotlib.pyplot as plt

marks = [40, 50, 60, 70, 80, 60, 70, 90, 85, 75]

plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
