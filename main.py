# here the meain gui is kept fo rhte project (using tkinter)

import tkinter as tk
import math as m
import audio_cap
from threading import Thread
import time

#initializing things
win_auto = tk.Tk()
win_auto.title("Windows Automator Assist")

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
output.pack()




#defining function to use in the program window
#defining listening function for recognizing the voice command form user 
def listen():
    audio_cap.messages.put(True)
    output.delete(0,tk.END)
    output.insert(0,"Listening...")
    audio_cap.RECORDING_STATUS = 'RECORDING'
    record = Thread(target=audio_cap.record_mic)
    record.start()
    transcribe = Thread(target=audio_cap.speech_recognization, args=(audio_cap.recordings,)) 
    transcribe.start()
    output.insert(tk.END,f"{text}")

def deaf():
    audio_cap.RECORDING_STATUS = 'STOP'
    output.delete(0,tk.END)
    audio_cap.messages.get()
    print(audio_cap.txt)
    output.insert(0,"Stoped Listening.")

listen_button = tk.Button(win_auto,
                          text="Listen",
                          command = listen,
                          bg="light green",
                          fg="black",
                          font=("Arial", 14)                          
)
listen_button.pack(padx=10,pady=10)

deaf_button = tk.Button(win_auto,
                        text = "Stop Speaking",
                        command = deaf,
                        bg="pink",
                        fg="black",
                        font=("Arial", 14)                       
                        )
deaf_button.pack(padx=10,pady=10)

tk.mainloop()
