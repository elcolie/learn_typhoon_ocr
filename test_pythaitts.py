import sounddevice as sd
import soundfile as sf
from pythaitts import TTS

tts = TTS()

# Works
# # วิธีที่ 1: บันทึกเป็นไฟล์ แล้วเล่นจากไฟล์
# file = tts.tts("ภาษาไทย ง่าย มาก มาก", filename="cat.wav")
# data, samplerate = sf.read(file)
# print(f"เล่นจากไฟล์: {file}")
# sd.play(data, samplerate)
# sd.wait()  # รอจนเล่นเสร็จ

# Works female sound
# Use VachanaTTS (default voices: th_f_1, th_m_1, th_f_2, th_m_2)
tts = TTS(pretrained="vachana")
file = tts.tts("ขุนนางชราตายปริศนาคาบ้านพัก", speaker_idx="th_f_1", filename="vachanatts.wav")
data, samplerate = sf.read(file)
print(f"เล่นจากไฟล์: {file}")
sd.play(data, samplerate)
sd.wait()  # รอจนเล่นเสร็จ

# Works
# Use Lunarlist ONNX (default)
# tts = TTS(pretrained="lunarlist_onnx")
# file = tts.tts("ภาษาไทย ง่าย มาก", filename="lunarlist.wav")
# data, samplerate = sf.read(file)
# print(f"เล่นจากไฟล์: {file}")
# sd.play(data, samplerate)
# sd.wait()  # รอจนเล่นเสร็จ

# Broken
# Use KhanomTan
# tts = TTS(pretrained="khanomtan")
# file = tts.tts("ภาษาไทย", speaker_idx="Linda", filename="kanontan.wav")
# data, samplerate = sf.read(file)
# print(f"เล่นจากไฟล์: {file}")
# sd.play(data, samplerate)
# sd.wait()  # รอจนเล่นเสร็จ
