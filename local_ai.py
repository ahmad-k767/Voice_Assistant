import requests
from config import OLLAMA_MODEL, OLLAMA_URL


def get_local_response(question):

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": question,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        return response.json()["response"]

    except requests.exceptions.ConnectionError:
        return "Local AI is not running. Please start Ollama."

    except Exception as e:
        return f"Local AI Error: {e}"