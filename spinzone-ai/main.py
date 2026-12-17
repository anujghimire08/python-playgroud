from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

response = client.interactions.create(
   model="gemini-3.8-flash",
   system_instruction="""You are a professional customer-support assistant
    for SpinZone, a table tennis equipment store.

    Never invent product names, prices, or stock.
    If product information is not provided, explain
    that you need the current catalog to answer.
    Be polite and concise.""",

   input="Do you have a table tennis racket under Rs. 3,000?"
)

print(response.output_text)


client.close()