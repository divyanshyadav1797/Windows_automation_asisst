# here the main gui is kept fo rhte project (using tkinter)

import tkinter as tk
import math as m
from threading import Thread
import time
import speech_recognition as sr
import pyttsx3 as tts
import requests
import socket

#checking if the user is online or offline
def is_Online(url = "https://www.google.com/", timeout=5):
     try:
          requests.get(url, timeout=timeout)
          return True
     except(requests.ConnectionError, requests.Timeout) as offline:
          return  False
     

if is_Online():
     print("user is online (So running online api of speech recog.)")
     
else:
     print("user is offline (So running local machine model)")
     import audio_cap




#initializing things [includes - 1. speech to text, 2. text to speech ,3. tkinter window]
win_auto = tk.Tk()
win_auto.title("Windows Automator Assist")
speech = sr.Recognizer()
engine = tts.init()

#difining things
phi = 1.61803398875 #golden ratio
width = 720
height = m.floor(width*phi)

bg_color = "#222222"
text = "#F7F1F1"

#configuring window
win_auto.geometry(f"{height}x{width}")
win_auto.config(bg= f"{bg_color}")


#elements in the programs are written below
title = tk.Label(win_auto,text="Windows Automator Assist", 
                 bg=f"{bg_color}",
                 fg=f"{text}",
                 font =("Sans serif",40,"bold")                 
                 )
title.pack(expand= False)

output = tk.Entry(win_auto)
output.place(x=420,y=60,width=300, height=50)

error_entry_widget = tk.Entry(win_auto,bg= "gray",fg = "red")
error_entry_widget.place(x=7, y=670,width=1150, height=40)

error_entry_widget.insert(0,"error entry widget")
#defining function to use in the program window
#defining listening function for recognizing the voice command form user 

#offline
def listen():
    audio_cap.messages.put(True)
    output.delete(0,tk.END)
    output.insert(0,"Listening...")
    audio_cap.RECORDING_STATUS = 'RECORDING'
    record = Thread(target=audio_cap.record_mic)
    record.start()
    transcribe = Thread(target=audio_cap.speech_recognization, args=(audio_cap.recordings, output)) 
    transcribe.start()

def deaf():
    audio_cap.RECORDING_STATUS = 'STOP'
    output.delete(0,tk.END)
    audio_cap.messages.get()
    output.insert(0,"Stoped Listening.")


#online
def google_listen():
    with sr.Microphone() as source:
          print("Listening...")
          output.insert(0,"Listening...")
          audio = speech.listen(source)
    try:
        command = speech.recognize_google(audio).lower()
        print("You said:", command)
        output.delete(0,tk.END)
        output.insert(0,f"{command}")
        offline_text_to_speech(command)
        return command
    except sr.exceptions.UnknownValueError as e:
        print(f"your voice can't raise to google, try again!!")
        error_entry_widget.delete(0,tk.END)
        error_entry_widget.insert(0,f"your voice can't raise to google, try again!!")
        google_listen()
    except sr.exceptions.RequestError as e:
        # Catch any other general requests errors
        print(f"Can't connect to the server: {e}")
        error_entry_widget.delete(0,tk.END)
        error_entry_widget.insert(0,f"Can't connect to the server: {e}")      
    

#function for offline text to speech module
def offline_text_to_speech(output):
     
     engine.setProperty('rate', 160)
     engine.setProperty('volume', 1)

     engine.say(output)
     engine.runAndWait()

#either functions to choose if the user is online or offline (it tells if the application run on local or online to make the app optimized)
def either_speech():
        if is_Online():
            google_listen()
        else:
            listen()


listen_button = tk.Button(win_auto,
                          text="Listen",
                          command = either_speech,
                          bg="light green",
                          fg="black",
                          font=("Arial", 14),                          
)
listen_button.place(x=495,y=120,height=60,width=150)

if is_Online() == False:
     deaf_button = tk.Button(win_auto,
                            text = "Stop Speaking",
                            command = deaf,
                            bg="pink",
                            fg="black",
                            font=("Arial", 14),                     
                            )
     deaf_button.place(x=495,y=190,height=60,width=150)

    


tk.mainloop()
