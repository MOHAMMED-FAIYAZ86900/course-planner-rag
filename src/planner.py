from openai import OpenAI
from src.prompts import build_prompt

client = OpenAI(
    api_key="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",
    base_url="https://openrouter.ai/api/v1",
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "Course Planner RAG"
    }
)

def generate_answer(query, context):
    prompt = build_prompt(query, context)

    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content