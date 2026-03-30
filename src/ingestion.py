from langchain_community.document_loaders import TextLoader
import os

def load_documents(folder_path="data/raw_docs"):
    docs = []

    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            loader = TextLoader(os.path.join(folder_path, filename), encoding="utf-8")
            loaded = loader.load()

            for doc in loaded:
                doc.metadata["source"] = filename

            docs.extend(loaded)

    return docs