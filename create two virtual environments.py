import subprocess
import sys
from pathlib import Path

subprocess.run([sys.executable, "-m", "venv", "env1"], check=True)
env1_python = Path("env1/Scripts/python.exe") if sys.platform == "win32" else Path("env1/bin/python")

subprocess.run([str(env1_python), "-m", "pip", "install", "requests", "flask"], check=True)

with open("requirements.txt", "w", encoding="utf-8") as file:
    subprocess.run([str(env1_python), "-m", "pip", "freeze"], stdout=file, check=True)

subprocess.run([sys.executable, "-m", "venv", "env2"], check=True)
env2_python = Path("env2/Scripts/python.exe") if sys.platform == "win32" else Path("env2/bin/python")
subprocess.run([str(env2_python), "-m", "pip", "install", "-r", "requirements.txt"], check=True)

print("Both virtual environments have the same packages.")
