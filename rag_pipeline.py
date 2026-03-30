import os

# -----------------------------
# STEP 1: LOAD DOCUMENTS
# -----------------------------
from langchain_community.document_loaders import TextLoader

docs = []
folder_path = "data/raw_docs"

print("Loading documents...")

for filename in os.listdir(folder_path):
    if filename.endswith(".txt"):
        file_path = os.path.join(folder_path, filename)
        
        loader = TextLoader(file_path, encoding="utf-8")
        loaded_docs = loader.load()
        
        # Add metadata (important for citations)
        for doc in loaded_docs:
            doc.metadata["source"] = filename
        
        docs.extend(loaded_docs)

print(f"✅ Loaded {len(docs)} documents")


# -----------------------------
# STEP 2: CHUNKING
# -----------------------------
from langchain_text_splitters import RecursiveCharacterTextSplitter

print("Splitting into chunks...")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=700,
    chunk_overlap=100
)

chunks = splitter.split_documents(docs)

print(f"✅ Created {len(chunks)} chunks")


# -----------------------------
# STEP 3: ADD METADATA
# -----------------------------
print("Adding metadata...")

for chunk in chunks:
    source_file = chunk.metadata.get("source", "")
    
    # Default course name from filename
    course_name = source_file.replace(".txt", "").upper()
    
    # Try to extract proper "Course:" line if present
    lines = chunk.page_content.split("\n")
    
    for line in lines:
        if line.startswith("Course:"):
            course_name = line
            break
    
    # Save metadata
    chunk.metadata["course"] = course_name

# -----------------------------
# STEP 4: CREATE EMBEDDINGS
# -----------------------------
print("Creating embeddings...")

from langchain_community.embeddings import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# -----------------------------
# STEP 5: CREATE FAISS DATABASE
# -----------------------------
print("Creating FAISS vector database...")

from langchain_community.vectorstores import FAISS

db = FAISS.from_documents(chunks, embedding)

db.save_local("faiss_index")

print("✅ FAISS database created successfully!")


# -----------------------------
# STEP 6: TEST RETRIEVAL
# -----------------------------
print("\n🔍 Testing retrieval...\n")

query = "What are prerequisites for CS161?"

results = db.similarity_search(query, k=3)

for i, r in enumerate(results):
    print(f"\nResult {i+1}:")
    print(r.page_content[:300])
    print("Metadata:", r.metadata)
    print("-" * 50)