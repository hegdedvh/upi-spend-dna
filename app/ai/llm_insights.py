import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def generate_ai_insight(metrics: dict) -> str:
    prompt = f"""
You are a financial behavior analyst.

Given these metrics:
{metrics}

Return:
1. A short financial summary
2. One risk insight
3. One positive observation

Do NOT give financial advice.
Keep it concise.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=100
    )

    return response.json()["response"]
