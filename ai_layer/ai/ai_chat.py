import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
MODEL = os.getenv("ANTHROPIC_MODEL")

# Conversation memory with system instruction
conversation_history = []

def ai_chat(user_query):

    conversation_history.append({
        "role": "user",
        "content": user_query
    })

    response = client.messages.create(
        model=MODEL,
        max_tokens=500,
        # System instruction goes here
        system="Respond in plain text suitable for voice assistants. Avoid markdown symbols like #, *, bullet points, or formatting.",
        messages=conversation_history
    )

    ai_response = response.content[0].text

    conversation_history.append({
        "role": "assistant",
        "content": ai_response
    })

    return ai_response