import pyautogui
import keyboard
# from pywinauto import Application
import selenium
import time
import speech_recognition as sr
import pyttsx3 as tts
from google import genai
from google.genai import types
import audio_cap

#initializing all the module used [includes - 1. speech to text, 2. text to speech]
speech = sr.Recognizer()
engine = tts.init()

#defining the functions [includes - 1. listening voice command, 2. performing diffrent oppration, 3. genrating output for the input given by AI api]

#defining listening function for recognizing the voice command form user
""" 
def listen():
     with sr.Microphone() as source:
          print("Listening...")
          audio = speech.listen(source)
     try:
          command = speech.recognize_google(audio).lower()
          print("You said:", command)
          return command    
     except:
          return "Something Went wrong!!!"    
"""

#defining text to speech function to reply to the audio form
def text_to_speech(output):
     engine.setProperty('rate', 160)
     engine.setProperty('volume', 1)

     engine.say(output)
     engine.runAndWait()

#defining function for opening application on the command of the user via speech   
def openApp(cmd):
     if command == "open notepad":
          # app = Application().start("notepad.exe")
          output = "notepad is opened"
          text_to_speech(output)
          return "notepad is opened"

#calling gemini model for reply of the command or question  asked in by the user
def gemini_integration(cmd):
     client = genai.Client(api_key='AIzaSyAVbh6HAzyJWyqEPg42OxZaB5rS2EjDFfE')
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



