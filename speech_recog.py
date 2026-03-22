import json
from vosk import Model, KaldiRecognizer
import time
from audio_cap import *
from main import *

# speech_recog_model = Model(model_path="/Users/aryan/Downloads/windows automation and assistant/Speech_recog_model/vosk-model-en-us-0.22-lgraph")

# rec = KaldiRecognizer(speech_recog_model, FRAME_RATE)
# rec.SetWords(True)

# def speech_recognization(output):

#     while not messages.get():
#         frames = recordings.get()
#         rec.AcceptWaveform(b''.join(frames))
#         result = rec.Result()
#         text = json.load(result)["text"]
