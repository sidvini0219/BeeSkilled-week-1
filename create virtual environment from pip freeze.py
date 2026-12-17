import subprocess
import sys
from pathlib import Path

with open("requirements.txt", "w", encoding="utf-8") as file:
    subprocess.run([sys.executable, "-m", "pip", "freeze"], stdout=file, check=True)

subprocess.run([sys.executable, "-m", "venv", "my_environment"], check=True)
new_python = Path("my_environment/Scripts/python.exe") if sys.platform == "win32" else Path("my_environment/bin/python")
subprocess.run([str(new_python), "-m", "pip", "install", "-r", "requirements.txt"], check=True)

print("Virtual environment created with the same listed packages.")
