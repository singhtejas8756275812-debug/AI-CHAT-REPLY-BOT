import pyautogui
import pyperclip
import time
from google import genai
import re
client = genai.Client(api_key="api key")



    
    

pyautogui.click(854, 1084)
time.sleep(0.5)



        # Give yourself a moment to switch to the target window
       # time.sleep(2)

        # Click the icon
        

       

        # Drag to select the text
pyautogui.moveTo(883, 248, duration=0.2)  
pyautogui.dragTo(1820, 918, duration=1, button='left')

time.sleep(1)

        # Copy selected text
pyautogui.hotkey('ctrl', 'c')

time.sleep(1)
pyautogui.click(889, 266)

        # Get clipboard contents
time.sleep(1)
copied_text = pyperclip.paste()

print(repr(copied_text))
        


response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents= f"""
            You are chatting as a real Indian human.

            Rules:
            - Reply like a real person, not like an AI.
            - Match the language of the message (Hindi, English or Hinglish).
            - If the user uses Hinglish, reply in Hinglish.
            - Keep the tone casual and friendly.
            - Don't say you are an AI.
            - Don't use robotic words.
            - Keep replies short unless the other person asks for details.
            - Use emojis only if they fit naturally.
            - Reply like a normal college student from India.
            - Don't over-explain.
            - Don't repeat the user's message.

            Message:
            {copied_text}
            """
            )

reply = response.text 
reply = response.text.strip()
print(reply)
pyperclip.copy(reply)

            # print(reply)

            # Click on the typing area
pyautogui.click(1150, 952)

time.sleep(0.2)

            # Paste
pyautogui.hotkey("ctrl", "v")

time.sleep(0.2)

            # Press Enter
pyautogui.press("enter")
            
            