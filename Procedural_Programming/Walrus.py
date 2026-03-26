#The walrus operator in Python is written as:
# :=

# It was introduced in Python 3.8 and is officially called the assignment expression operator.

# 🔹 What It Does

# It allows you to assign a value to a variable as part of an expression.

# Before Python 3.8, assignment (=) was only allowed as a statement — not inside expressions like if, while, or comprehensions.

# For example, before the walrus operator, you would write:

name = input("Enter your name:")
if name:
    print("Your name is , " , name)

# With the walrus operator, you can combine these steps into one line:

if (name := input("Enter your name : ")):
    print("Your name is , " , name)

# The walrus operator can also be used in loops. For example, you can read input until the user types "exit":
while(n := input("Enter a number ( or exit to quit) : ")) != "exit":
    print("You entered : " , n )



# 🔹 Important Notes
# Works only in Python 3.8+
# Cannot replace normal assignment everywhere
# Overusing it can make code harder to read
# Best used when it improves clarity

# 🔹 When NOT to Use It
# ❌ When it makes code confusing
# ❌ When simple assignment before the statement is clearer
# ❌ In complex nested expressions

# 🔹 Quick Rule of Thumb
# Use the walrus operator when:
# You need a value for both checking AND using immediately.    

