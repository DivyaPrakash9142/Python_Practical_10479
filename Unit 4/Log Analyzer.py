
# Name: Divya Prakash
# Roll No: __RU-25-10479________
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime

# Generate sample log file
with open("server.log", "w") as file:
    for i in range(1, 21):
        if i % 3 == 0:
            level = "ERROR"
        elif i % 3 == 1:
            level = "INFO"
        else:
            level = "WARNING"

        file.write(
            f"2026-12-19 09:{i:02d}:00 {level} Server request number {i} completed successfully\n"
        )

# Read and analyze log file
with open("server.log", "r") as file:
    lines = file.readlines()

total_lines = len(lines)
total_words = 0
total_characters = 0

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

word_count = Counter()

for line in lines:
    total_words += len(line.split())
    total_characters += len(line)

    for level in severity:
        if level in line:
            severity[level] += 1

    for word in line.split():
        word = word.lower().strip(".,:!")
        if word:
            word_count[word] += 1

# Generate report
with open("report.txt", "w") as file:
    file.write("===== SERVER LOG REPORT =====\n")
    file.write("Total Lines: " + str(total_lines) + "\n")
    file.write("Total Words: " + str(total_words) + "\n")
    file.write("Total Characters: " + str(total_characters) + "\n")

    file.write("\n===== SEVERITY REPORT =====\n")

    for level, count in severity.items():
        file.write(f"{level}: {count}\n")

    file.write("\n===== TOP 5 FREQUENT WORDS =====\n")

    for word, count in word_count.most_common(5):
        file.write(f"{word}: {count}\n")

# Append timestamp to audit file
with open("audit.txt", "a") as file:
    file.write("Execution Time: " + str(datetime.now()) + "\n")

print("Log analysis completed!")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)
print("Severity:", severity)
print("Top 5 Words:", word_count.most_common(5))
print("Report saved in report.txt")
