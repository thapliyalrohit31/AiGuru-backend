from openai import OpenAI
from app.core.config import OPEN_AI_KEY

client = OpenAI(api_key=OPEN_AI_KEY)


def continue_interview(history):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=history
    )

    return response.choices[0].message.content