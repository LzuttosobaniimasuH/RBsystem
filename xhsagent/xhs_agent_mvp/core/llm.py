from openai import OpenAI
import config

client = OpenAI(api_key=config.OPENAI_API_KEY)

def generate(prompt: str) -> str:
    resp = client.chat.completions.create(
        model=config.MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8
    )
    return resp.choices[0].message.content