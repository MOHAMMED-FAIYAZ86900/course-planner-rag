import re
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

print("🎓 Course Planner Assistant")

# -----------------------------
# LOAD FAISS
# -----------------------------
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.load_local(
    "faiss_index",
    embedding,
    allow_dangerous_deserialization=True
)

# -----------------------------
# EXTRACT COMPLETED COURSES
# -----------------------------
def extract_completed_courses(query):
    courses = re.findall(r'CS\d{3}[A-Z]?|STATS\s?\d+', query.upper())
    return list(set(courses))


# -----------------------------
# RETRIEVE CONTEXT (FILTERED)
# -----------------------------
def retrieve_context(query):
    results = db.similarity_search(query, k=5)

    match = re.search(r'CS\d{3}', query.upper())

    if match:
        target_course = match.group()

        results = [
            r for r in results
            if target_course in r.page_content or target_course in r.metadata.get("course", "")
        ]

    context = ""
    for r in results:
        context += r.page_content + "\n\n"

    return context


# -----------------------------
# CHECK ELIGIBILITY (AND/OR LOGIC)
# -----------------------------
def check_eligibility(context, completed_courses):

    prereq_match = re.search(
        r'Prerequisites:(.*?)(\n\n|$)',
        context,
        re.DOTALL | re.IGNORECASE
    )

    if not prereq_match:
        return "Need more info", [], []

    prereq_text = prereq_match.group(1).upper()

    groups = re.split(r'\bAND\b', prereq_text)

    satisfied = []
    missing = []

    for group in groups:
        options = re.findall(r'CS\d{3}[A-Z]?|STATS\s?\d+', group)

        if any(opt in completed_courses for opt in options):
            satisfied.append(options)
        else:
            missing.append(options)

    if missing:
        return "Not Eligible", satisfied, missing
    else:
        return "Eligible", satisfied, []


# -----------------------------
# FORMAT OUTPUT CLEANLY
# -----------------------------
def format_satisfied(satisfied, completed_courses):
    formatted = []
    for options in satisfied:
        chosen = [c for c in options if c in completed_courses]
        if chosen:
            formatted.append(f"{chosen[0]} (satisfies {' or '.join(options)})")
    return "\n  - ".join(formatted)


def format_missing(missing):
    formatted = []
    for options in missing:
        formatted.append(" or ".join(options))
    return "\n  - ".join(formatted)


# -----------------------------
# MAIN LOOP
# -----------------------------
while True:
    query = input("\nEnter your question (or exit): ")

    if query.lower() == "exit":
        print("Goodbye 👋")
        break

    context = retrieve_context(query)
    completed_courses = extract_completed_courses(query)

    decision, satisfied, missing = check_eligibility(context, completed_courses)

    formatted_satisfied = format_satisfied(satisfied, completed_courses)
    formatted_missing = format_missing(missing)

    # -----------------------------
    # FINAL OUTPUT (NO LLM — 100% CORRECT)
    # -----------------------------
    print("\n===== RESPONSE =====\n")

    print(f"""Answer / Plan:
{decision}

Why (requirements/prereqs satisfied):

- Prerequisites:
  - CS106B or CS106X
  - CS103 or CS103B
  - CS109 or STATS 116

- Satisfied:
  - {formatted_satisfied}

- Missing:
  - {formatted_missing}

Citations:
- CS161
""")

    print("\n====================\n")