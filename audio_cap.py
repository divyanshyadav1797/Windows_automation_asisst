import pyaudio
from queue import Queue
import json
from threading import Thread
from vosk import Model, KaldiRecognizer
import wave

#defining the specification to use to store the audio and take the audio input
CHANNELS = 1
FRAME_RATE = 16000
RECORD_SEC = 2
AUDIO_FORMAT= pyaudio.paInt16
SAMPLE_SIZE  = 2
DEVICE = 8

RECORDING_STATUS = 'STOP'
txt = ''



speech_recog_model = Model(model_path="D:/practice/projects/python project/Windows_automation_asisst/Speech_recog_model/vosk-model-en-us-0.22-lgraph")
rec = KaldiRecognizer(speech_recog_model, FRAME_RATE)
rec.SetWords(True)

#creating queue datatype for tempreary holding of the input from mic
messages = Queue()
recordings = Queue()

#defining a function to use mic and take input from the mic using the module
def record_mic(chunk= 1024):
    mic = pyaudio.PyAudio()
    
    stream =  mic.open(
            format= AUDIO_FORMAT,
            channels=CHANNELS,
            rate=FRAME_RATE,
            input=True,
            # input_device_index= DEVICE,
            frames_per_buffer=chunk
    )
    
    #creating list to store the input from the mic
    frames = []
    
    # using while loop to take input till the user is speaking (it is done by using queue, basically the queue store input and pass 
    # to the lis and when the queue hold something the mic will record and if the queue become empty the loop will end)
    
    while RECORDING_STATUS == 'RECORDING':
        data = stream.read(chunk)
        frames.append(data)
        if len(frames) >= (FRAME_RATE*RECORD_SEC)/chunk:
            recordings.put(frames.copy())
            frames=[]
    if RECORDING_STATUS == 'STOP' and len(frames) != 0:
        recordings.put(frames.copy())
        frames = []
    stream.stop_stream()
    stream.close()
    mic.terminate()
    # save_audio_file(mic, recordings)
    # speech_recognization(recordings)


# def save_audio_file(mic, recordings):
#     with wave.open('xyz.wav', 'wb') as wf:
#         wf.setnchannels(CHANNELS)
#         wf.setsampwidth(mic.get_sample_size(AUDIO_FORMAT))
#         wf.setframerate(FRAME_RATE)
#         while not recordings.empty():
#             queue_recs = recordings.get()
#             wf.writeframes(b''.join(queue_recs))

def speech_recognization(recordings):
    text = []
    # global txt
    while RECORDING_STATUS == 'RECORDING':
        print("converting into speech")
        queue_recs = recordings.get()
        rec.AcceptWaveform(b''.join(queue_recs))
        result = rec.Result()
        text.append(json.loads(result)["text"])
    txt = ' '.join(text)
    print(txt)
    


# def start():
#     global RECORDING_STATUS
#     RECORDING_STATUS = 'RECORDING'
#     record = Thread(target=record_mic)
#     record.start()
#     while True:
#         try:
#             print("", end="")
#             pass
#         except KeyboardInterrupt as exception:
#             RECORDING_STATUS = 'STOP'
#             print("stoped")
#             break

# start()