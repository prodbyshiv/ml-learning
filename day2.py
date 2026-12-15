import matplotlib.pyplot as plt

# days = [1, 2, 3, 4, 5]
# temperature = [25, 27, 26, 30, 32]

# plt.plot(days, temperature)

# plt.xlabel("Days")
# plt.ylabel("Temperature")
# plt.title("Temperature Trend")

# plt.show()

# subjects = ["Math", "Physics", "Chemistry"]
# marks = [85, 75, 90]

# plt.bar(subjects, marks)

# plt.xlabel("Subjects")
# plt.ylabel("Marks")
# plt.title("Subject Wise Marks")

# plt.show()

ages = [18, 19, 20, 20, 21, 21, 22, 23, 23, 24, 25]

plt.hist(ages, bins=5, edgecolor="black")

plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution")

plt.show()