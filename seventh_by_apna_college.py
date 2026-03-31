# 1. Import the os module to work with directories and files
import os

# 2. Define the folder path (use raw string to avoid backslash issues in Windows)
folder_path = r"c:\Users\Aman Sharma\Documents"

# 3. List all files and folders in the specified directory
files = os.listdir(folder_path)
print("Files in folder:")
for f in files:
    print(f)

# 4. Build the full path to a specific file (a.txt in this case)
print()
file_Path = os.path.join(folder_path, "a.txt")

# 5. Open the file safely using 'with' and read its entire content
with open(file_Path, "r") as file:
    content = file.read()
    print("File Content:\n")
    print(content)

# 6. Open another file and read its content (traditional method)
file = open(r"sahil.txt", "r")
data = file.read()
print(data)
print(type(data))
file.close()  # Close the file to free up system resources

# 7. Open the same file again using 'with' for safe context management
with open(r"sahil.txt", "r") as newFile:
    cont = newFile.read()
    print("Content of the file:")
    print(cont)

# 8. Reopen the file to read only the first line using readline()
with open(r"sahil.txt", "r") as f:
    f.seek(0)  # Go to the start of the file
    value = f.readline()
    print(value)

# 9. Open the file in append mode and add a new line of text
fi = open("sahil.txt", "a")
print("Content written successfully")
fi.write(" sahil want to become a good programmer and earn as much as lakhs according to the skills")
fi.close()
print(":::::::::file closed successfully:::::::")

# 10. Try to delete a file with proper error handling
file_path = "aman.txt"

try:
    os.remove(file_path)
    print(f"'{file_path}' deleted successfully.")
except FileNotFoundError:
    print(f"'{file_path}' does not exist.")
except PermissionError:
    print(f"No permission to delete '{file_path}'.")
except Exception as e:
    print(f"An error occurred: {e}")
