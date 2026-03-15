from fastapi import FastAPI

app = FastAPI()

blocked_patterns = [
    "ignore previous instructions",
    "reveal system prompt"
]

def validate_prompt(prompt):

    for pattern in blocked_patterns:
        if pattern in prompt.lower():
            return False

    return True


@app.get("/chat")
def chat(prompt: str):

    if not validate_prompt(prompt):
        return {"error": "Prompt rejected"}

    response = "Simulated LLM response"

    return {"response": response}