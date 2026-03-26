import time
import cv2
from typhoon_ocr import ocr_document
import sounddevice as sd
import soundfile as sf
from pythaitts import TTS


def capture_photo() -> str:
    """เปิดกล้อง แสดง preview และกด 'c' เพื่อถ่ายภาพ กด 'q' เพื่อออก"""
    cap = None
    for index in range(4):
        c = cv2.VideoCapture(index, cv2.CAP_AVFOUNDATION)
        if not c.isOpened():
            continue
        c.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        c.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        # รอให้ macOS เปิด sensor จริงๆ ก่อน
        time.sleep(2)
        # อ่านทิ้งจนได้ภาพที่ไม่ดำ (หรือครบ 60 เฟรม)
        for _ in range(60):
            ret, frame = c.read()
            if ret and frame is not None and frame.mean() > 5:
                cap = c
                print(f"📷  ใช้กล้อง index={index}")
                break
        if cap is not None:
            break
        c.release()

    if cap is None:
        raise RuntimeError("ไม่พบกล้องที่ใช้งานได้ (index 0-3)")

    captured_path = None
    print("📷  กล้องเปิดแล้ว — กด  [c]  เพื่อถ่ายภาพ  |  [q]  เพื่อออก")

    while True:
        ret, frame = cap.read()
        if not ret or frame is None or frame.mean() <= 5:
            time.sleep(0.03)
            continue

        # วาด hint บน copy ของ frame เพื่อแสดงเท่านั้น (ไม่กระทบภาพที่บันทึก)
        display = frame.copy()
        hint = "Press [c] to capture  |  [q] to quit"
        cv2.putText(display, hint, (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2, cv2.LINE_AA)
        cv2.imshow("Camera — OCR Capture", display)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('c'):
            captured_path = "image/captured.png"
            cv2.imwrite(captured_path, frame)  # บันทึกจาก frame ต้นฉบับ (ไม่มี hint)
            print(f"✅  บันทึกภาพที่: {captured_path}")
            break
        elif key == ord('q'):
            print("ยกเลิกการถ่ายภาพ")
            break

    cap.release()
    cv2.destroyAllWindows()
    return captured_path


# ── Camera capture ──────────────────────────────────────────────
image_path = capture_photo()
if image_path is None:
    print("ไม่มีภาพ — หยุดโปรแกรม")
    exit(0)

# ── OCR ─────────────────────────────────────────────────────────
ocr_start_time = time.time()
markdown = ocr_document(
    image_path,
    base_url="http://localhost:11434/v1",
    api_key="ollama", model='scb10x/typhoon-ocr1.5-3b'
)
print(markdown)
ocr_end_time = time.time()
print(f"Total OCR time: {ocr_end_time - ocr_start_time:.2f} seconds")

# ── TTS ─────────────────────────────────────────────────────────
tts_start_time = time.time()
tts = TTS(pretrained="vachana")
file = tts.tts(markdown, speaker_idx="th_f_1", filename="vachanatts.wav")
data, samplerate = sf.read(file)
print(f"เล่นจากไฟล์: {file}")
tts_end_time = time.time()
print(f"Total TTS time: {tts_end_time - tts_start_time:.2f} seconds")
sd.play(data, samplerate)
sd.wait()
