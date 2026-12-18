from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)
result=  client.responses.create(
    model="openrouter/free",
    instructions="you are the helpfull assistant.",
    input="Give me the name,age and city of an fictional persorn"

)
print(result.output_text)

