import os
from google import genai
client = genai.Client(api_key="AQ.Ab8RN6J_RJgtHem--7jPkZ5K5QxVr6usQFmF-7EQFscEPyHMU")w
print("🤖 Gemini Chatbot Initialized! Type 'quit' or 'exit' to stop.\n")
chat = client.chats.create(model="gemini-2.5-flash")
while True:
    user_message = input("You: ")
    if user_message.lower() in ['quit', 'exit']:
        print("Bot: Goodbye!")
        break
    if not user_message.strip():
        continue
    try:
        response = chat.send_message(user_message)
        print(f"Bot: {response.text}\n")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Please ensure your GEMINI_API_KEY environment variable is set correctly.\n")