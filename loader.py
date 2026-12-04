from pathlib import Path

def load_notes(folder):
    documents = []
    folder_path = Path(folder)
    for file_path in folder_path.glob("*.txt"):
        with open(file_path, "r") as f:
            text = f.read()
        documents.append({"source": file_path.name, "text": text})
    return documents