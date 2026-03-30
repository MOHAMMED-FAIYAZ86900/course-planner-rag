from rag_app import retrieve_context, generate_answer

queries = []

with open("evaluation_queries.txt", "r") as f:
    for line in f:
        if line.strip() and not line.startswith("#"):
            queries.append(line.strip())

results = []

for q in queries:
    print(f"\n🔍 Query: {q}")
    
    context, _ = retrieve_context(q)
    answer = generate_answer(q, context)
    
    print(answer)
    print("-" * 50)

print("\n✅ Evaluation completed!")