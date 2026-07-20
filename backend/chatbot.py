from google import genai
from config import GOOGLE_API_KEY

client = genai.Client(api_key=GOOGLE_API_KEY)

def get_response(user_message: str):
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=user_message,
    )
    return response.text