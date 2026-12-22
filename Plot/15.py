import matplotlib.pyplot as plt

marks = [40, 50, 60, 70, 80, 50, 60, 70, 90]

plt.hist(marks, bins=5)
plt.title("Marks Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
