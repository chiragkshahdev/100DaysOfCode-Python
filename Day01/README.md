## Today's Day 1: We are using File Handling Process using Python

## What We Use in File Handling In Python

# 1. Writing to a File
# 2. Reading from a File
# 3. Appending to a File
# 4. Reading Line by Line 



# Day 1: File Handling in Python
# 100 Days of Code Challenge

# 1. Writing to a File
with open("notes.txt", "w") as file:
    file.write("Day 1: Starting 100 Days Of Python\n")
    file.write("Today we are learning File Handling in Python\n")
    print("File 'notes.txt' Created and data written.")

# 2. Reading from a File
with open("notes.txt", "r") as file:
    content = file.read()
    print("\nReading file content:")
    print(content)

# 3. Appending to a File   
with open("notes.txt", "a") as file:
    file.write("Appending new line: Day 1 completed✅\n")
    print("New data appended to the file.")

# 4. Reading line by line
print("\nReading file line by line:")
with open("notes.txt", "r") as file:
    for line in file:
        print(line.strip())     