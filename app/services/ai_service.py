import ollama
from app.config import CONFIG

def generate_response(prompt: str):
    response = ollama.chat(
        model="phi",
        messages=[
            {"role": "user", "content": prompt}
        ],
        options={
            "temperature": CONFIG["llm"]["temperature"],
            "num_predict": CONFIG["llm"]["max_tokens"]
        }
    )

    return response["message"]["content"]