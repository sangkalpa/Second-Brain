import chromadb

client = chromadb.PersistentClient(path="brain_db")
collection = client.get_or_create_collection("notes")

print(collection.count())

def search(question, n = 3):
    results = collection.query(
        query_texts = [question],
        n_results = n
    )
    return results

results = search("why do things fall to the ground?")
print(results["metadatas"][0][0]["source"])
print(results["documents"][0][0][:200])