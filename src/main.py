
import cv2
import time
from collections import deque, Counter
import mediapipe as mp
try:
    import pyttsx3
    TTS_AVAILABLE = True
except Exception:
    TTS_AVAILABLE = False

from gesture_map import MAP_TEXT
from utils import overlay_text, speak, count_open_fingers, majority_vote

DWELL_MS = 300
COOLDOWN_MS = 600
SMOOTH_WINDOW = 7
USE_TTS = True  # set False to disable speaking

def main():
    print("Siap! Gesture: 1=Halo, 2=Nama Saya, 3=Waluyo. ESC untuk keluar.")
    if USE_TTS and not TTS_AVAILABLE:
        print("[INFO] pyttsx3 tidak tersedia. TTS dimatikan otomatis.")
    engine = None
    if USE_TTS and TTS_AVAILABLE:
        engine = pyttsx3.init()

    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )
    draw = mp.solutions.drawing_utils

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Webcam tidak ditemukan.")

    history = deque(maxlen=SMOOTH_WINDOW)
    current_id = None
    since_ms = 0
    last_commit_ms = 0
    last_text = ""

    while True:
        ok, frame = cap.read()
        if not ok: break
        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        res = hands.process(rgb)

        now_ms = time.time() * 1000
        detected_id = None

        if res.multi_hand_landmarks:
            hand = res.multi_hand_landmarks[0]
            draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
            lms = hand.landmark
            n_open = count_open_fingers(lms)  # 0..3 (index, middle, ring)
            detected_id = n_open if n_open in (1,2,3) else 0

        history.append(detected_id)
        voted = majority_vote([h for h in history if h is not None])

        if voted in (1,2,3):
            if current_id != voted:
                current_id = voted
                since_ms = now_ms
            else:
                stable = (now_ms - since_ms) >= DWELL_MS
                cool = (now_ms - last_commit_ms) >= COOLDOWN_MS
                if stable and cool:
                    text = MAP_TEXT.get(current_id, "")
                    if text:
                        last_text = text
                        if USE_TTS and TTS_AVAILABLE:
                            speak(engine, text)
                    last_commit_ms = now_ms
                    current_id = None
                    since_ms = 0
        else:
            current_id = None
            since_ms = 0

        overlay_text(frame, last_text)
        cv2.imshow("Gesture → Text (ESC to quit)", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
