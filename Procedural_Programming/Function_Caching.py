# Functional caching in Python is a technique to store the results of expensive function calls so
#  that the next time you call the function with the same arguments, it can return the result immediately 
# instead of recalculating. This makes your programs faster.

# 🔹 Built-in Way: functools.lru_cache

# Python’s functools module provides a decorator called lru_cache (Least Recently Used cache) to implement functional caching easily.

# Benefits of Functional Caching
# Faster repeated function calls
# Useful for recursive functions
# Saves CPU for expensive computations
# Transparent and easy to implement

import time 
from functools import lru_cache
@lru_cache(maxsize=None)  # Cache results with unlimited size
def fx(n):
    time.sleep(5)
    return n*5

fx(10)  # Takes 5 seconds
print("done of 10")
fx(12)  # Takes 5 seconds
print("done of 12")
fx(14)  # Takes 5 seconds
print("done of 14")
fx(15)  # Takes 5 seconds
print("done of 15")


#repeating the same calls will be faster
fx(10)  # Takes 5 seconds
print("done of 10")
fx(12)  # Takes 5 seconds
print("done of 12")
fx(14)  # Takes 5 seconds
print("done of 14")
fx(15)  # Takes 5 seconds
print("done of 15")

fx(20)
print("done of 20")