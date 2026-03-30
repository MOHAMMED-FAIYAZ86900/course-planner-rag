from langchain_community.vectorstores import FAISS

def create_vector_store(chunks, embedding):
    db = FAISS.from_documents(chunks, embedding)
    db.save_local("faiss_index")
    return db

def load_vector_store(embedding):
    return FAISS.load_local(
        "faiss_index",
        embedding,
        allow_dangerous_deserialization=True
    )