from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)
result = client.responses.create(
    model="openrouter/free",
    input="what is the square root of 49"   
)
print(result.output_text)

result = client.responses.create(
    model="openrouter/free", 
    instructions= "you are an helpfull assistant",
    input=[
        {"role":"user","content":"My name is bharani"},
        {"role":"assistant","content":"Nice to meet you bharani"},
        {"role":"user","content":"what is my name?"}
    ]
)
print(result.output_text)
#system prompt,temperature,max_tokens
result= client.responses.create(
    model="openrouter/free",
    instructions="you are the helpfull assistant,who give clear and brief answers.",
    input= "explain the OOP concept in python?",
    temperature=0.6,
    max_output_tokens=50

)     
print(result.output_text)
print(f"input tokens:{result.usage.input_tokens}")
print(f"output tokens:{result.usage.output_tokens}")
print(f"total tokens:{result.usage.total_tokens}")
stream = client.responses.create(
    model="openrouter/free",
    instructions="you are the helpfull assistant.",
    input="tell me an shot story about robot",
    max_output_tokens=700,
    stream=True


)
for event in stream:
    if hasattr(event,'delta'):
        print(event.delta,end="",flush=True)