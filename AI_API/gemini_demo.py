from google import genai
import os 
from dotenv import load_dotenv
load_dotenv()

client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY")
    )

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Explain photosynthysis."
)

print(interaction.output_text)
print("---------------------------------")
print(interaction)