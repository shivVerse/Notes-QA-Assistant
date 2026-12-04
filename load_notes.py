from pathlib import Path

documents = []

for file_path in Path("notes").glob("*.txt"):
    with open(file_path) as f:
        text = f.read()
    documents.append({"source": file_path.name, "text": text})

print(len(documents))
print(documents[0]["source"])

for doc in documents:
    print(doc["source"], len(doc["text"]))