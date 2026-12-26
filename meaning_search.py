import chromadb

notes = [
    "The library is open from 9 am to 8 pm on weekdays.",
    "Hostel fees must be paid before 10 January.",
    "The robotics club meets every Friday in Lab 3.",
]

client = chromadb.Client()
collection = client.create_collection("notes")
collection.add(documents=notes, ids=["n1", "n2", "n3"])

question = "When can I borrow books?"
result = collection.query(query_texts=[question], n_results=1)
print(result["documents"][0][0])
