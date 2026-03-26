import time
from typhoon_ocr import ocr_document
import sounddevice as sd
import soundfile as sf
from pythaitts import TTS

tts = TTS()

ocr_start_time = time.time()
markdown = ocr_document(
    "image/back-cover.png",
    base_url="http://localhost:11434/v1",
    api_key="ollama", model='scb10x/typhoon-ocr1.5-3b'
)
print(markdown)
ocr_end_time = time.time()
print(f"Total OCR time: {ocr_end_time - ocr_start_time:.2f} seconds")

tts_start_tiem = time.time()
tts = TTS(pretrained="vachana")
file = tts.tts(markdown, speaker_idx="th_f_1", filename="vachanatts.wav")
data, samplerate = sf.read(file)
print(f"เล่นจากไฟล์: {file}")
tts_end_time = time.time()
print(f"Total TTS time: {tts_end_time - tts_start_tiem:.2f} seconds")
sd.play(data, samplerate)
sd.wait()  # รอจนเล่นเสร็จ
