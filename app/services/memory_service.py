from app.config import CONFIG

# simple in-memory storage
memory_store = []

def store_memory(text: str):
    memory_store.append(text)

def get_context():
    return "\n".join(memory_store[-CONFIG["memory"]["max_context"]:])