# A generator in Python is a special type of function that returns values one at a time instead of all at once.

# 🔹 Simple Definition

# 👉 A generator is a function that uses the keyword yield to produce a sequence of values one by one.

# Normal function vs Generator
# Normal function

def numbers():
    return [1, 2, 3]

print(numbers())
# Returns all values at once
# Uses more memory



def my_generator():
    for i in range(500000):
        yield i 


gen = my_generator()
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))


# 🔹 Why use Generators?

# ✅ Memory efficient
# ✅ Faster for large data
# ✅ Used in:

# File reading
# Data streaming
# Large loops


# 🔹 Key Difference
# | Feature   | List      | Generator        |
# | --------- | --------- | ---------------- |
# | Syntax    | `[ ]`     | `( )`            |
# | Memory    | High      | Low              |
# | Execution | Immediate | Lazy (on demand) |

# 🔹 Important Point
# 👉 Generator remembers its state between calls.