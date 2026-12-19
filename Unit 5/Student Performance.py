
# Name: Divya Prakash
# Roll No: _RU-25-10479_________
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Student dataset: 20 students and 5 subjects
data = {
    "Name": [
        "Aman", "Ravi", "Priya", "Neha", "Rahul",
        "Pooja", "Ankit", "Karan", "Simran", "Divya",
        "Rohan", "Sneha", "Vikas", "Nisha", "Arjun",
        "Meena", "Raj", "Kavita", "Sahil", "Anjali"
    ],
    "Python": [85, 70, 92, 65, 45, 95, 88, 72, 55, 90,
               78, 82, 60, 75, 89, 68, 91, 84, 73, 96],
    "Math": [80, 65, 95, 70, 40, 90, 85, 75, 50, 88,
             82, 78, 62, 72, 93, 69, 86, 81, 74, 97],
    "DSA": [75, 72, 90, 60, 42, 94, 87, 68, 58, 92,
            80, 85, 65, 77, 88, 70, 89, 83, 76, 95],
    "Networking": [82, 68, 88, 72, 48, 91, 84, 78, 52, 89,
                   79, 81, 63, 74, 90, 67, 85, 86, 70, 94],
    "English": [88, 75, 94, 80, 55, 92, 89, 82, 60, 95,
                84, 87, 70, 79, 91, 73, 90, 85, 78, 96]
}

df = pd.DataFrame(data)

subjects = ["Python", "Math", "DSA", "Networking", "English"]

# Calculate subject averages
averages = df[subjects].mean()

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Grade calculation
def get_grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(get_grade)

print("Student Performance:")
print(df)

print("\nSubject Averages:")
print(averages)

print("\nGrade Distribution:")
print(df["Grade"].value_counts())

# Chart 1: Bar Chart
plt.figure(figsize=(8, 5))

bars = plt.bar(subjects, averages)

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
grade_count = df["Grade"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=[0.1 if i == 0 else 0 for i in range(len(grade_count))]
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")

plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(8, 5))

plt.hist(df["Percentage"], bins=6, edgecolor="black")

plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")

plt.savefig("histogram.png", dpi=300)
plt.show()

# Save student report
df.to_csv("student_report.csv", index=False)

print("\nAll Charts Generated Successfully!")
print("1. bar_chart.png")
print("2. pie_chart.png")
print("3. histogram.png")
print("4. student_report.csv")
f