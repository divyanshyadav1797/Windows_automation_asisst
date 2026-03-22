# import pyttsx3

# # Initialize the engine
# engine = pyttsx3.init()

# # Text to be spoken
# text = "Hello, world! This is an offline text-to-speech example."

# # Optional: Adjust speech properties (rate and volume)
# engine.setProperty('rate', 150) # Speed in words per minute (wpm)
# engine.setProperty('volume', 0.9) # Volume (0.0 to 1.0)

# # Enqueue the text to be spoken
# engine.say(text)

# # Run the speech synthesis and wait for it to complete
# engine.runAndWait()


# from google import genai
# from google.genai import types

# client = genai.Client(api_key='AIzaSyAVbh6HAzyJWyqEPg42OxZaB5rS2EjDFfE')

# prompt = input("enter the question you want to ask: ")

# response = client.models.generate_content(
#     model='gemini-2.5-flash',
#     contents=types.Part.from_text(text=prompt),
#     config=types.GenerateContentConfig(
#         temperature=0,
#         top_p=0.95,
#         top_k=20,
#     ),
# )
# print(response.text)

#{'index': 2, 'structVersion': 2, 'name': 'Headset (OnePlus BulletsWireles', 'hostApi': 0, 'maxInputChannels': 1, 'maxOutputChannels': 0, 'defaultLowInputLatency': 0.09, 'defaultLowOutputLatency': 0.09, 'defaultHighInputLatency': 0.18, 'defaultHighOutputLatency': 0.18, 'defaultSampleRate': 44100.0}
#{'index': 1, 'structVersion': 2, 'name': 'Microphone Array (Realtek(R) Au', 'hostApi': 0, 'maxInputChannels': 2, 'maxOutputChannels': 0, 'defaultLowInputLatency': 0.09, 'defaultLowOutputLatency': 0.09, 'defaultHighInputLatency': 0.18, 'defaultHighOutputLatency': 0.18, 'defaultSampleRate': 44100.0}
#{'index': 8, 'structVersion': 2, 'name': 'Headset (OnePlus BulletsWireless Z2 ANC)', 'hostApi': 1, 'maxInputChannels': 1, 'maxOutputChannels': 0, 'defaultLowInputLatency': 0.12, 'defaultLowOutputLatency': 0.0, 'defaultHighInputLatency': 0.24, 'defaultHighOutputLatency': 0.0, 'defaultSampleRate': 44100.0} 

import pyaudio
from queue import Queue

messages = Queue()
recordings = Queue()


#defining the specification to use to store the audio and take the audio input
CHANNELS = 1
FRAME_RATE = 16000
RECORD_SEC = 20
AUDIO_FORMAT= pyaudio.paInt16
SAMPLE_SIZE  = 2
DEVICE = 8

#defining a function to use mic and take input from the mic using the module
def record(chunk= 1024):
    mic = pyaudio.PyAudio()

    stream =  mic.open(
            format= AUDIO_FORMAT,
            channels=CHANNELS,
            rate=FRAME_RATE,
            input=True,
            input_device_index= DEVICE,
            frames_per_buffer=chunk
    )

    #creating list to store the input from the mic
    frames = []

    # using while loop to take input till the user is speaking (it is done by using queue, basically the queue store input and pass 
    # to the lis and when the queue hold something the mic will record and if the queue become empty the loop will end)
    while not messages.empty():
        data = stream.read(chunk)
        frames.append(data)
        if len(frames) >= (FRAME_RATE*RECORD_SEC)/chunk:
            recordings.put(frames.copy())
            frames=[]

    stream.stop_stream()
    stream.close()
    mic.terminate()
