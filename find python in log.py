file_name = "log.txt"

with open(file_name, "r", encoding="utf-8") as file:
    content = file.read()

if "python" in content.lower():
    print("The word 'python' is present in the log file.")
else:
    print("The word 'python' is not present in the log file.")
