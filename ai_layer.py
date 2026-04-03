from openai import OpenAI

client = OpenAI(
    api_key="sk-eb9cd693be86488186343c56c33c7b3c",
    base_url="https://api.deepseek.com"
)

def generate_response(prompt: str) -> str:
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content