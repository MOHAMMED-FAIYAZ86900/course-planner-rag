from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100
    )
    chunks = splitter.split_documents(docs)

    for chunk in chunks:
        source = chunk.metadata.get("source", "")
        course_name = source.replace(".txt", "").upper()

        for line in chunk.page_content.split("\n"):
            if line.startswith("Course:"):
                course_name = line
                break

        chunk.metadata["course"] = course_name

    return chunks