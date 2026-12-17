from pathlib import Path

folder = Path("tables")
folder.mkdir(exist_ok=True)

for number in range(2, 21):
    file_path = folder / f"table_{number}.txt"
    with open(file_path, "w", encoding="utf-8") as file:
        for i in range(1, 11):
            file.write(f"{number} x {i} = {number * i}\n")

print("Tables from 2 to 20 saved in the 'tables' folder.")
