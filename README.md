Perfect 👌 — this is the **last polish before submission**.
I’ll give you **clean, professional `requirements.txt` + README.md** (ready to copy).

---

# 📄 ✅ 1. `requirements.txt` (FINAL)

Keep it **minimal + stable**:

```txt
langchain
langchain-community
langchain-text-splitters
faiss-cpu
sentence-transformers
openai
```

---

# 📄 ✅ 2. `README.md` (PROFESSIONAL FINAL VERSION)

Copy this exactly 👇

```markdown
# 🎓 Course Planner RAG Assistant

## 📌 Overview
This project implements a **Retrieval-Augmented Generation (RAG)** based assistant that helps students plan courses using academic catalog data.

The system answers:
- Prerequisite eligibility questions
- Course planning queries
- Program requirement queries

It ensures:
- ✅ Grounded answers (no hallucination)
- ✅ Correct prerequisite reasoning (AND/OR logic)
- ✅ Structured outputs with citations
- ✅ Safe abstention when data is missing

---

## 🧠 System Architecture

1. **Data Collection**
   - Course pages (20+)
   - Program requirements
   - Academic policies

2. **RAG Pipeline**
   - Document ingestion (TextLoader)
   - Chunking (RecursiveCharacterTextSplitter)
   - Embeddings (MiniLM)
   - Vector store (FAISS)

3. **Query Processing**
   - Retrieve relevant course context
   - Extract student completed courses
   - Apply prerequisite logic (AND / OR)

4. **Decision Layer (Key Feature)**
   - Deterministic prerequisite validation (Python logic)
   - Avoids LLM hallucination

---

## 📂 Project Structure

```

course-planner-rag/
│
├── data/
│   └── raw_docs/
│       ├── cs106a.txt
│       ├── cs106b.txt
│       ├── cs161.txt
│       ├── ...
│       ├── program_requirements.txt
│       ├── academic_policies.txt
│
├── rag_pipeline.py
├── rag_app.py
├── evaluate.py
├── evaluation_queries.txt
│
├── requirements.txt
├── README.md
├── report.pdf

````

---

## ⚙️ Setup Instructions

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
````

---

### 2️⃣ Build FAISS index

```bash
python rag_pipeline.py
```

---

### 3️⃣ Run Assistant

```bash
python rag_app.py
```

---

### 4️⃣ Run Evaluation

```bash
python evaluate.py
```

---

## 🧪 Example Query

```
Can I take CS161 if I completed CS106B and CS103?
```

### ✅ Output

```
Answer / Plan:
Not Eligible

Why:

- Prerequisites:
  - CS106B or CS106X
  - CS103 or CS103B
  - CS109 or STATS 116

- Satisfied:
  - CS106B (satisfies CS106B or CS106X)
  - CS103 (satisfies CS103 or CS103B)

- Missing:
  - CS109 or STATS 116

Citations:
- CS161
```

---

## 📊 Evaluation

* 25+ test queries
* Prerequisite checks
* Multi-hop reasoning
* Program requirement queries
* Safe abstention cases

Metrics:

* ✅ Citation coverage
* ✅ Eligibility correctness
* ✅ Abstention accuracy

---

## 🚀 Key Features

* 🔍 Retrieval-Augmented Generation (RAG)
* 📚 Catalog-grounded reasoning
* 🧠 AND/OR prerequisite handling
* ⚙️ Deterministic decision logic
* 🛡️ No hallucination (strict grounding)
* 📄 Structured output format

---

## ⚠️ Limitations

* Course availability (term-wise) not included
* Instructor permissions not modeled
* Assumes clean catalog data

---

## 🔮 Future Improvements

* Add multi-term course planning
* Integrate schedule availability
* Build UI (Streamlit/Gradio)
* Add agent-based workflow (CrewAI)

---

## 👤 Author

**Mohammed Faiyaz**
AI & ML Student, RV College of Engineering

---

## 📌 Submission

* GitHub Repository ✔
* Report PDF ✔
* Evaluation Results ✔
* (Optional) Demo ✔

```

---

