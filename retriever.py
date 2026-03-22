from app.db.faiss_index import faiss_index

def retrieve(query):
    return faiss_index.search(query)