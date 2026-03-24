import pyautogui
import keyboard
# from pywinauto import Application
import selenium
import time
from google import genai
from google.genai import types
import audio_cap

#initializing all the module used 



#defining the functions [includes - 1. listening voice command, 2. performing diffrent oppration, 3. genrating output for the input given by AI api]

#defining listening function for recognizing the voice command form user

  


#defining text to speech function to reply to the audio form


#calling gemini model for reply of the command or question  asked in by the user
def gemini_integration(cmd):
     client = genai.Client(api_key='AIzaSyA1uRJP-X9LT6-GHt8xVDHyNwP1auHCusU')
     response = client.models.generate_content(
     model='gemini-2.5-flash',
     contents=types.Part.from_text(text=cmd + "In short"),
     config=types.GenerateContentConfig(
          temperature=0,
          top_p=0.95,
          top_k=20,
     ),
     )
     print(response.text)
     return response.text

command=1
# response = gemini_integration(command)
# text_to_speech(response)



