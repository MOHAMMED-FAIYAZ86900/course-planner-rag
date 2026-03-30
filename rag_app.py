from src.embedding import get_embedding_model
from src.vector_store import load_vector_store
from src.retriever import retrieve_context
from src.planner import generate_answer

def main():
    print("🎓 Course Planner Assistant")

    embedding = get_embedding_model()
    db = load_vector_store(embedding)

    while True:
        query = input("\nEnter your question (or exit): ")

        if query.lower() == "exit":
            break

        context, _ = retrieve_context(query, db)
        answer = generate_answer(query, context)

        print("\n===== RESPONSE =====\n")
        print(answer)

if __name__ == "__main__":
    main()