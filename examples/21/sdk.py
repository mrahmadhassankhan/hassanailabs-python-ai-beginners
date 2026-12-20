from google import genai
from google.genai import errors

client = genai.Client()            # reads GEMINI_API_KEY from the environment
try:
    response = client.models.generate_content(model="gemini-2.5-flash", contents="Say hello in five words.")
    print(response.text)
except errors.APIError as e:
    print("Error", e.code, e.message)
