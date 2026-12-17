import chromadb

client = chromadb.PersistentClient(path="brain_db")
collection = client.get_or_create_collection("notes")

print(collection.count())
