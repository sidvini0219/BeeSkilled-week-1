from pathlib import Path

old_name = Path("this.txt")
new_name = Path("renamed_by_python.txt")

if old_name.exists():
    old_name.rename(new_name)
    print("File renamed successfully.")
else:
    print("this.txt was not found in the current folder.")
