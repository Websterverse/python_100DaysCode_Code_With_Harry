#The shutil module in Python is a high-level file operations library used for working with files and directories—especially when you need more than basic file handling.

# It builds on lower-level modules like os and os.path.

# 🔹 What shutil is Used For
# Copying files and directories
# Moving files
# Deleting directory trees
# Archiving (zip, tar, etc.)
# Disk usage info


# 🔹 Common Functions
# 1️⃣ Copy a file
import shutil

# shutil.copy("Walrus.py", "destination.txt")

# Copies file content + permissions
# Destination can be a file or directory


# 2️⃣ Copy with metadata
# shutil.copy2("Walrus.py", "destination1.txt")

# 3️⃣ Copy entire directory
# shutil.copytree("source_dir", "destination_dir")

# Recursively copies everything
# Destination must NOT exist

# 4️⃣ Move files or folders
# shutil.move("source.txt", "new_location.txt")

# Works like cut + paste
# Can move directories too

# 5️⃣ Delete a directory 
# shutil.rmtree("directory_to_delete")

# 6️⃣ Get disk usage
# shutil.disk_usage("/")

# 7️⃣ Create archives (zip, tar)
# shutil.make_archive("archive_name", "zip", "source_dir")

# 8️⃣ Extract archives
# shutil.unpack_archive("archive.zip", "destination_dir")

#| Feature       | `os`       | `shutil`   |
# | ------------- | ---------- | ---------- |
# | Level         | Low-level  | High-level |
# | File copy     | ❌ (manual) | ✅ built-in |
# | Directory ops | Basic      | Advanced   |
# | Archiving     | ❌          | ✅          |


# 🔹 Important Notes
# Always handle exceptions for file operations:

# Be careful with rmtree() — no undo!

# 🔹 When to Use shutil

# Use it when you need:

# Simple file copying/moving
# Directory operations
# Backup scripts
# File management automation