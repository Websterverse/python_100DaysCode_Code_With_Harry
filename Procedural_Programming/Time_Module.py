#The time module in Python is a built-in module that provides functions for working 
# with time-related tasks, such as measuring time, pausing execution, and formatting
#  dates and times. It’s often used for performance measurement, scheduling, or working with timestamps.


#1.  Getting the current time
# time.time() → Returns the current time in seconds since the epoch (January 1, 1970, 00:00:00 UTC).
import time

current_time = time.time()
print("Current timestamp:", current_time)

# 2. Pausing execution
# time.sleep(seconds) → Suspends execution for the given number of seconds.

print("Start")
time.sleep(3)  # Pauses for 3 seconds
print("End after 3 seconds")

# 3. Getting the current local time
# time.localtime() → Returns a struct_time object representing local time.
# time.gmtime() → Returns UTC time.

local_time = time.localtime()
print("Local time:", local_time)
print("Hour:", local_time.tm_hour)

# 4. Formatting time
# time.strftime(format, t) → Converts a struct_time object into a formatted string.

formatted_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
print("Formatted local time:", formatted_time)

# 5.Converting string to time
# time.strptime(string, format) → Parses a string into struct_time.

time_string = "2026-03-24 15:30:00"
parsed_time = time.strptime(time_string, "%Y-%m-%d %H:%M:%S")
print(parsed_time)

# 6. Measuring execution time

start = time.time()
# Some code
time.sleep(2)
end = time.time()
print("Execution time:", end - start, "seconds")


