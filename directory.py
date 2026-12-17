
# Import the os module
import os

# Specify the directory path
directory_path = "."

# Get the contents of the directory
contents = os.listdir(directory_path)

# Print the contents
print("Contents of the directory:")

for item in contents:
    print(item)
