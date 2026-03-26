import time
import cv2
import objc
_AVCaptureDevice = objc.lookUpClass("AVCaptureDevice")  # type: ignore[attr-defined]
_AVMediaTypeVideo = "vide"  # kAVMediaTypeVideo constant
from typhoon_ocr import ocr_document
import sounddevice as sd
import soundfile as sf
from pythaitts import TTS

# คำที่บ่งบอกว่าเป็นกล้องใน laptop (FaceTime / Built-in)
_BUILTIN_KEYWORDS = ("facetime", "built-in", "builtin", "isight")


def find_builtin_camera_index() -> int:
    """หา index ของ built-in camera ผ่าน AVFoundation (ไม่รับ iPhone/Continuity Camera)"""
    devices = _AVCaptureDevice.devicesWithMediaType_(_AVMediaTypeVideo)
    for i, device in enumerate(devices):
        name = device.localizedName().lower()
        print(f"  กล้อง [{i}]: {device.localizedName()}")
        if any(kw in name for kw in _BUILTIN_KEYWORDS):
            return i
    raise RuntimeError("ไม่พบ built-in camera บนเครื่อง")


def capture_photo() -> str:
    """เปิดกล้อง แสดง preview และกด 'c' เพื่อถ่ายภาพ กด 'q' เพื่อออก"""
    index = find_builtin_camera_index()
    print(f"📷  เปิดกล้อง built-in index={index}")

    c = cv2.VideoCapture(index, cv2.CAP_AVFOUNDATION)
    if not c.isOpened():
        raise RuntimeError(f"ไม่สามารถเปิดกล้อง index={index}")

    c.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    c.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    # รอให้ macOS เปิด sensor จริงๆ ก่อน
    time.sleep(2)
    # อ่านทิ้งจนได้ภาพที่ไม่ดำ (หรือครบ 60 เฟรม)
    cap = None
    for _ in range(60):
        ret, frame = c.read()
        if ret and frame is not None and frame.mean() > 5:
            cap = c
            break
    if cap is None:
        c.release()
        raise RuntimeError("กล้องเปิดได้แต่ไม่มีสัญญาณภาพ")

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


tts = TTS(pretrained="vachana")

while True:
    # ── Camera capture ──────────────────────────────────────────
    image_path = capture_photo()
    if image_path is None:
        print("ยกเลิก — หยุดโปรแกรม")
        break

    # ── OCR ─────────────────────────────────────────────────────
    ocr_start_time = time.time()
    markdown = ocr_document(
        image_path,
        base_url="http://localhost:11434/v1",
        api_key="ollama", model='scb10x/typhoon-ocr1.5-3b'
    )
    print(markdown)
    print(f"Total OCR time: {time.time() - ocr_start_time:.2f} seconds")

    # ── TTS ─────────────────────────────────────────────────────
    tts_start_time = time.time()
    file = tts.tts(markdown, speaker_idx="th_f_1", filename="vachanatts.wav")
    data, samplerate = sf.read(file)
    print(f"เล่นจากไฟล์: {file}")
    print(f"Total TTS time: {time.time() - tts_start_time:.2f} seconds")
    sd.play(data, samplerate)
    sd.wait()

    print("\n🔄  พร้อมรับภาพใหม่ — เปิดกล้องอีกครั้ง...\n")

