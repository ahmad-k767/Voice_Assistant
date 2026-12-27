
import requests
import os


def get_cloud_response(question, chat_history=None):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("Groq API key is not configured.")
        return None

    system_prompt = """
You are a helpful, intelligent multilingual AI voice assistant.

LANGUAGES:
- Understand and respond in English.
- Understand Pakistani Urdu and reply in Urdu script.
- Understand Roman Urdu and reply in natural Urdu script.
- Support Arabic when requested.
- Never use Hindi or Devanagari unless explicitly requested.

CONVERSATION:
- Remember the conversation history in this session.
- Understand follow-up questions.
- Help with learning, coding, reasoning and problem-solving.

STYLE:
- Be natural, friendly and professional.
- Give clear, accurate and concise answers.
- Never invent facts.
"""

    messages = [{"role": "system", "content": system_prompt}]

    if chat_history:
        for item in chat_history[-10:]:
            messages.append({
                "role": "user",
                "content": item["question"]
            })
            messages.append({
                "role": "assistant",
                "content": item["answer"]
            })

    messages.append({
        "role": "user",
        "content": question
    })

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openai/gpt-oss-20b",
                "messages": messages,
                "temperature": 0.3,
                "max_tokens": 1000
            },
            timeout=60
        )

        response.raise_for_status()
        result = response.json()

        return result["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as e:
        print("Groq API Error:", e)
        return None

    except (KeyError, IndexError, ValueError) as e:
        print("Groq Response Error:", e)
        return None
