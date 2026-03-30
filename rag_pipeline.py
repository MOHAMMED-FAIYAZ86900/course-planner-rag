import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

print("📂 Loading documents...")

docs = []
folder_path = r"E:\course-planner-rag\data\raw_docs"

for filename in os.listdir(folder_path):
    if filename.endswith(".txt"):
        loader = TextLoader(os.path.join(folder_path, filename), encoding="utf-8")
        loaded_docs = loader.load()

        for doc in loaded_docs:
            doc.metadata["source"] = filename

        docs.extend(loaded_docs)

print(f"✅ Loaded {len(docs)} documents")

# -----------------------------
# CHUNKING
# -----------------------------
print("✂️ Splitting documents...")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=700,
    chunk_overlap=100
)

chunks = splitter.split_documents(docs)

print(f"✅ Created {len(chunks)} chunks")

# -----------------------------
# ADD METADATA
# -----------------------------
print("🏷️ Adding metadata...")

for chunk in chunks:
    source = chunk.metadata.get("source", "")
    course_name = source.replace(".txt", "").upper()

    for line in chunk.page_content.split("\n"):
        if line.startswith("Course:"):
            course_name = line
            break

    chunk.metadata["course"] = course_name

# -----------------------------
# EMBEDDINGS
# -----------------------------
print("🧠 Creating embeddings...")

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------
# VECTOR STORE
# -----------------------------
print("📦 Creating FAISS index...")

db = FAISS.from_documents(chunks, embedding)
db.save_local("faiss_index")

print("✅ FAISS index created successfully!")