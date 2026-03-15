import requests
#from core.config import AI_API_KEY, AI_API_URL

def ask_ai(messages):

    prompt = messages[-1]["content"]

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()

    # safe fallback
    if "response" in result:
        return {"analysis": result["response"]}

    else:
        return {"analysis": str(result)}