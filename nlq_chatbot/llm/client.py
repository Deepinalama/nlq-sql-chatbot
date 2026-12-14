import re

from groq import Groq

from nlq_chatbot.config.settings import GROQ_API_KEY
from nlq_chatbot.llm.prompts import build_system_prompt

MODEL_NAME = "openai/gpt-oss-120b"

_client = Groq(api_key=GROQ_API_KEY)


def generate_sql(question: str) -> str:
    """Translate a natural-language question into a SQL string."""
    response = _client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": build_system_prompt()},
            {"role": "user", "content": question},
        ],
        temperature=0.0,
    )
    sql = response.choices[0].message.content.strip()
    return re.sub(r"^```sql|```$", "", sql, flags=re.IGNORECASE).strip()