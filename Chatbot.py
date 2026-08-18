from dotenv import load_dotenv
import os
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def interact(research):
    try:

        interaction = client.interactions.create(
            model= "gemini-3.5-flash-lite",
            input = research,
            timeout = 15
        )
        return interaction
    except Exception as e:
        print(f"Something went wrong, Error: {e}")
        return None

while True:
    prompt = input("What would you like to do(press quit to exit): ")
    if prompt.lower() == "quit":
        print("Thank you for using our Chatbot!")
        break
    if prompt == "":
        print("Please enter a prompt")
        continue
    else:
        response = interact(prompt)
        if response is None:
            continue
        print("====================")
        print(f"{response.output_text}")
        print("====================")



