# Regular expressions (regex) in Python** are a way to **search, match, and manipulate text** based on patterns. They are super useful for validating data, extracting information, or replacing text.

# Python provides regex functionality via the built-in **`re` module**.


## 🔹 Basic Syntax

# Some common patterns:

# | Pattern | Meaning                                       |
# | ------- | --------------------------------------------- |
# | `.`     | Any single character                          |
# | `^`     | Start of string                               |
# | `$`     | End of string                                 |
# | `*`     | 0 or more repetitions                         |
# | `+`     | 1 or more repetitions                         |
# | `?`     | 0 or 1 repetition                             |
# | `[abc]` | Matches `a` or `b` or `c`                     |
# | `\d`    | Any digit (0-9)                               |
# | `\w`    | Any alphanumeric character (a-z, A-Z, 0-9, _) |
# | `\s`    | Any whitespace                                |
# | `\b`    | Word boundary                                 |


## 🔹 Import the module

import re

## 🔹 Common Functions

### 1️⃣ `re.search()`

# Checks if a pattern exists **anywhere** in a string.

text = "My number is 12345"
pattern = r"\d+"

match = re.search(pattern, text)
if match:
    print("Found:", match.group())

### 2️⃣ `re.match()`

# Checks if a pattern matches **at the beginning** of a string.

text = "12345 is my number"
match = re.match(r"\d+", text)
if match:
    print(match.group())

### 3️⃣ `re.findall()`

# Finds **all occurrences** of a pattern.

text = "I have 2 cats and 3 dogs"
numbers = re.findall(r"\d+", text)
print(numbers)

### 4️⃣ `re.sub()`

# Replace text matching a pattern.

text = "I like cats"
new_text = re.sub(r"cats", "dogs", text)
print(new_text)

### 5️⃣ `re.split()`

# Split a string by a pattern.

text = "apple,banana;orange"
fruits = re.split(r"[,;]", text)
print(fruits)

## 🔹 Example: Validate an Email


import re

email = "test@example.com"
pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

if re.match(pattern, email):
    print("Valid email")
else:
    print("Invalid email")

## 🔹 Why Use Regular Expressions

# * Search complex patterns in text
# * Validate formats (emails, phone numbers, passwords)
# * Extract information from logs, HTML, or files
# * Replace or clean text efficiently


