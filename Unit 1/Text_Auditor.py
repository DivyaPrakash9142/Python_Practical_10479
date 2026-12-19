
# Name: Divya Prakash
# Roll No: RU-25-10479__________
# Unit: 1
# Question: 1.2

text = input("Enter a paragraph: ")
password = input("Enter a password: ")

words = text.split()
sentences = [s for s in text.split('.') if s.strip()]

upper = lower = digits = special = spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n===== TEXT REPORT =====")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

print("\nPalindrome words:")
for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

print("\nReversed words:")
for word in words:
    print(word[::-1], end=" ")

print("\n\nMasked preview:")
print(text[:3] + "*" * max(0, len(text) - 3))

# Password checking
score = 0

if len(password) >= 10:
    score += 1
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
if " " not in password:
    score += 1

print("\n===== PASSWORD REPORT =====")
print("Password strength:", score, "/5")

if score >= 4:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")
