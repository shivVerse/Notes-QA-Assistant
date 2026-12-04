from loader import load_notes

docs = load_notes("notes")
print(len(docs))
for doc in docs:
    print(doc["source"], len(doc["text"]))
