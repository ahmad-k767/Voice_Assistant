from cloud_ai import get_cloud_response
from local_ai import get_local_response
from config import USE_CLOUD_AI, USE_LOCAL_AI


def get_ai_response(question):

    if not question.strip():
        return "Please ask me something."

    # First try Cloud AI
    if USE_CLOUD_AI:
        cloud_response = get_cloud_response(question)

        if cloud_response:
            return cloud_response

    # If Cloud AI fails, try Local AI
    if USE_LOCAL_AI:
        return get_local_response(question)

    return "No AI service is currently available."