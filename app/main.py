from sentence_transformers import SentenceTransformer
import pandas as pd
import faiss
import numpy as np
import sqlite3

# Load model
print("Loading model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# Connect to database
conn = sqlite3.connect("medical.db")

# Load data from DB
print("Loading data from database...")
df = pd.read_sql_query("SELECT * FROM symptoms", conn)

# Prepare documents
documents = []

for _, row in df.iterrows():
    text = f"""
    Disease: {row['Disease']}
    Fever: {row['Fever']}
    Cough: {row['Cough']}
    Fatigue: {row['Fatigue']}
    Blood Pressure: {row['Blood Pressure']}
    Cholesterol: {row['Cholesterol Level']}
    """
    documents.append(text)

# Create embeddings
print("Creating embeddings...")
embeddings = model.encode(documents)

# Create FAISS index
print("Building search index...")
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(np.array(embeddings))

print("\n✅ System Ready!")

# Query loop
while True:
    print("\n💬 Example: fever, cough, fatigue")
    query = input("\nEnter symptoms (or type 'exit'): ")

    if query.lower() == "exit":
        print("Exiting...")
        break

    query_embedding = model.encode([query])
    D, I = index.search(query_embedding, k=3)

    print("\n🧠 AI Medical Assistant:")

    for i in I[0]:
        disease = df.iloc[i]['Disease']
        fever = df.iloc[i]['Fever']
        cough = df.iloc[i]['Cough']

        print(f"\n➡️ Possible Disease: {disease}")
        print(f"   Symptoms: Fever={fever}, Cough={cough}")

    print("\n💡 Advice:")
    print("This is a basic prediction. Please consult a doctor.")