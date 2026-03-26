import sounddevice as sd
import soundfile as sf
from pythaitts import TTS

tts = TTS()

# Not works
# # วิธีที่ 1: บันทึกเป็นไฟล์ แล้วเล่นจากไฟล์
# file = tts.tts("เห็นว่าเป็นคนจีนไปแดกข้าวร้านดังในจังหวัดแต่ไม่มีที่จอดเลยขับเข้าไปจอดในบ้านคนอื่นโดยไม่ได้ขออนุญาต  เจ้าของบ้านกำลังจะออกไปทำงานมาเห็นตอนแรกถามทางร้าน ร้านบอกไม่ใช่ของรถลูกค้าเจ้าของบ้านเลยล็อคบ้าน ละออกไปทำงานแม่งเลย ตอนหลังร้านถึงโทรมาบอกว่ารถลูกค้า", filename="cat.wav")
# data, samplerate = sf.read(file)
# print(f"เล่นจากไฟล์: {file}")
# sd.play(data, samplerate)
# sd.wait()  # รอจนเล่นเสร็จ

# Works female sound
# Use VachanaTTS (default voices: th_f_1, th_m_1, th_f_2, th_m_2)
tts = TTS(pretrained="vachana")
file = tts.tts("เจ้าของบ้านกำลังจะออกไปทำงานมาเห็นตอนแรกถามทางร้าน ร้านบอกไม่ใช่ของรถลูกค้าเจ้าของบ้านเลยล็อคบ้าน ละออกไปทำงานแม่งเลย ตอนหลังร้านถึงโทรมาบอกว่ารถลูกค้า", speaker_idx="th_f_1", filename="vachanatts.wav")
data, samplerate = sf.read(file)
print(f"เล่นจากไฟล์: {file}")
sd.play(data, samplerate)
sd.wait()  # รอจนเล่นเสร็จ

# Not works
# Use Lunarlist ONNX (default)
# tts = TTS(pretrained="lunarlist_onnx")
# file = tts.tts("เจ้าของบ้านกำลังจะออกไปทำงานมาเห็นตอนแรกถามทางร้าน ร้านบอกไม่ใช่ของรถลูกค้าเจ้าของบ้านเลยล็อคบ้าน ละออกไปทำงานแม่งเลย ตอนหลังร้านถึงโทรมาบอกว่ารถลูกค้า", filename="lunarlist.wav")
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
