import json
from src.retriever import retrieve_context
from src.planner import generate_answer
from src.vector_store import load_vector_store
from src.embedding import get_embedding_model

embedding = get_embedding_model()
db = load_vector_store(embedding)

with open("evaluation/test_queries.json") as f:
    queries = json.load(f)

for q in queries:
    print("\nQuery:", q)
    context, _ = retrieve_context(q, db)
    answer = generate_answer(q, context)
    print(answer)