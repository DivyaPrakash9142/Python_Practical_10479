
# Name: Divya Prakash
# Roll No: ___RU-25-10479_______
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET
import html

# Create CSV file
students = [
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Ravi", "AI", 78, "Pass"],
    [3, "Priya", "CSE", 92, "Pass"],
    [4, "Neha", "AI", 65, "Pass"],
    [5, "Rahul", "Cyber", 45, "Fail"],
    [6, "Ankit", "CSE", 88, "Pass"],
    [7, "Pooja", "Cyber", 95, "Pass"],
    [8, "Karan", "AI", 72, "Pass"],
    [9, "Simran", "CSE", 55, "Fail"],
    [10, "Divya", "Cyber", 90, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(students)

# Read CSV file
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        records.append(row)

# Statistics
scores = [r["Score"] for r in records]

print("Mean:", sum(scores) / len(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Total Students:", len(records))

# Group-wise count
print("\nBranch-wise Count:")

for branch in set(r["Branch"] for r in records):
    count = sum(1 for r in records if r["Branch"] == branch)
    print(branch, ":", count)

# Filter students scoring 70 or above
filtered = [r for r in records if r["Score"] >= 70]

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export XML
root = ET.Element("Students")

for student in filtered:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Export HTML
with open("students.html", "w") as file:
    file.write("<html><body><h2>Student Report</h2><table border='1'>")

    file.write("<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>")

    for student in filtered:
        file.write("<tr>")
        for key in ["ID", "Name", "Branch", "Score", "Status"]:
            file.write("<td>" + html.escape(str(student[key])) + "</td>")
        file.write("</tr>")

    file.write("</table></body></html>")

print("\nETL Pipeline Completed!")
print("Created: students.csv")
print("Created: students.json")
print("Created: students.xml")
print("Created: students.html")
print("Filtered Students:", len(filtered))
