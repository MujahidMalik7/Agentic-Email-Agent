import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_text(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            full_text = f.read()
            return full_text
    except Exception as e:
        print(f"Error reading file: {e}")
        return None
    
def chunk_text(text, chunk_size=1000, overlap=200):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)

        if end >= len(text):
            break
        start = end - overlap

    return chunks

def build_FAISS_index(chunks):
    embeddings = model.encode(chunks).astype('float32')
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    return index, chunks

def search_index(index, query, chunks, top_k=4):
    query_embedding = model.encode([query]).astype('float32')
    distances, indices = index.search(query_embedding, top_k)
    results = [chunks[i] for i in indices[0]]
    return "\n\n".join(results)

def rag_work():
    text = extract_text('knowledge_base/company_info.txt')
    chunk = chunk_text(text)
    index, chunks = build_FAISS_index(chunk)
    return index, chunks    