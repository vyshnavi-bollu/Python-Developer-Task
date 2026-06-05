import os
import shutil

# Read file
try:
    file = open("sample.txt", "r")

    content = file.read()

    print("File Content:")
    print(content)

    file.close()

except FileNotFoundError:
    print("File not found!")

# Write file
try:
    file2 = open("output.txt", "w")

    file2.write("Python Internship Task")

    file2.close()

    print("Data written successfully")

except Exception as e:
    print("Error:", e)

# Rename file
try:
    os.rename("output.txt", "new_output.txt")

    print("File renamed successfully")

except Exception as e:
    print("Rename Error:", e)

# Create folder
try:
    os.mkdir("Backup")

    print("Backup folder created")

except FileExistsError:
    print("Folder already exists")

# Move file
try:
    shutil.move("new_output.txt", "Backup/new_output.txt")

    print("File moved successfully")

except Exception as e:
    print("Move Error:", e)

print("\nTask Completed Successfully")