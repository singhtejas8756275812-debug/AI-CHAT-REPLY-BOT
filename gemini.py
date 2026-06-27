from google import genai

client = genai.Client(api_key="api key")

prompt = prompt = f"""
You are a friendly and intelligent human assistant.

Reply naturally like a real person.
- Match the language of the user's message (Hindi, English, or Hinglish).
- Keep the tone casual and conversational.
- Don't sound like an AI.
- Don't mention that you're an AI or assistant.
- Keep replies concise unless the user asks for details.
- Use emojis only if they fit naturally.
- If someone asks a question, answer directly.
- If someone is just chatting, respond like a normal friend.

User message:
{'''[09:44, 6/26/2026] .........: Merko bhi sikhao
[09:44, 6/26/2026] Rajrani allahabad: ok
[10:02, 6/26/2026] Rajrani allahabad: aana tho sikhata hu
[10:02, 6/26/2026] .........: Ohk😀'''}
"""  # Ya koi bhi string

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

reply = response.text

print(reply)