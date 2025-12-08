import string
text = input("Enter text: ")
cleaned = ''.join(c for c in text if c not in string.punctuation)
print("Without punctuation:", cleaned)