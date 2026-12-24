
import requests
import os


def get_cloud_response(question, chat_history=None):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Groq API key is not configured."

    try:
        messages = [
            {
                "role": "system",
                "content": """
You are a helpful bilingual voice assistant.

LANGUAGE:
1. Reply in the same language as the user.
2. Use natural Pakistani Urdu for Urdu.
3. Use English for English.
4. Understand mixed Urdu and English.

CONVERSATION MEMORY:
1. Use the conversation history to understand previous questions.
2. Remember details shared earlier in the current session.
3. Answer questions about earlier conversations using that history.
4. Never invent personal information.
5. If information is missing, politely say you don't know.

Keep answers clear, friendly and conversational.
"""
            }
        ]

        # Add the previous conversation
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

        # Add the current question
        messages.append({
            "role": "user",
            "content": question
        })

        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openai/gpt-oss-20b",
                "messages": messages,
                "temperature": 0.5,
                "max_tokens": 1000
            },
            timeout=60
        )

        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"]

    except Exception as e:
        print("Cloud AI Error:", e)
        return None
