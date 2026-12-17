file_names = ["1.txt", "2.txt", "3.txt"]

for file_name in file_names:
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            print(f"Contents of {file_name}:")
            print(file.read())
    except FileNotFoundError:
        print(f"{file_name} is missing. Please create the file and try again.")

print("Program finished.")
