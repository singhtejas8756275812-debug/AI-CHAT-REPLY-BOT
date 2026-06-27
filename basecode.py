import pyautogui
import pyperclip
import time
from google import genai
import re

client = genai.Client(api_key="api key")

pyautogui.click(854, 1084)
time.sleep(0.5)

last_message = ""  
# Ek naya variable jo bot ke khud ke last reply ko yaad rakhega
last_bot_reply = ""  

print("Bot start ho gaya hai... loop chal raha hai.")

while True:
    # 1. Text select karke copy karo
    pyautogui.moveTo(883, 248, duration=0.2)  # your coordinates of chat page's starting
    pyautogui.dragTo(1820, 918, duration=1, button='left') #chat page's ending
    time.sleep(0.5)

    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.5)
    
    pyautogui.click(889, 266)
    time.sleep(0.5)

    copied_text = pyperclip.paste().strip()

    # Check karo ki naya message aaya hai aur wo bot ka khud ka last reply nahi hai
    if copied_text and copied_text != last_message and copied_text != last_bot_reply:
        print(f"Naya message detect hua: {repr(copied_text)}")
        
        last_message = copied_text

        # Gemini Prompt ko thoda aur sharp kar diya hai
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents= f"""
            You are chatting as a real Indian human. 
            You are talking to your friend nidheesh.

            CRITICAL RULE: 
            Analyze the incoming message. If the message looks like something YOU just sent or if it's a repetition of your own tone/previous lines, or if it doesn't look like a message from Mummy, reply with exactly the word "SKIP" and nothing else.

            Otherwise, follow these rules for nidheesh's message:
            - Reply like a real person (a friend ), not like an AI.
            - Match the language of the message (Hindi, English or Hinglish).
            - Keep the tone casual, respectful, and friendly.
            - Keep replies short.
            - Reply like a normal college student from India.

            Message:
            {copied_text}
            """
        )

        reply = response.text.strip()
        
        # Agar Gemini ne detect kiya ki ye khud ka message hai, toh skip kar do
        if reply.upper() == "SKIP":
            print("Khud ka message detect hua ya naya reply nahi mila. Skipping...")
            time.sleep(3)
            continue

        print(f"Gemini ka reply: {reply}")
        
        # Bot ka reply save kar lo taaki agli baar ispe reply na kare
        last_bot_reply = reply
        
        pyperclip.copy(reply)

        # Typing area pe click aur paste
        pyautogui.click(1150, 952)
        time.sleep(0.2)
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.2)
        
        pyautogui.press("enter")
        
    else:
        print("nideesh ke naye reply ka wait ho raha hai...")
        time.sleep(3)