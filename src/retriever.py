def retrieve_context(query, db, k=5):
    results = db.similarity_search(query, k=k)

    context = ""
    sources = []

    for r in results:
        context += r.page_content + "\n\n"
        sources.append(r.metadata.get("course", "Unknown"))

    return context, sources