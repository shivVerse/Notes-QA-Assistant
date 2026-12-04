from pathlib import Path

folder = Path("notes")
for file_path in folder.glob("*.txt"):
    print(file_path)