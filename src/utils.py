
import cv2
from collections import Counter

def finger_up(lms, tip, pip):
    # Koordinat y lebih kecil = lebih atas (screen coord)
    return lms[tip].y < lms[pip].y

def count_open_fingers(lms):
    # Hanya hitung tiga jari (telunjuk, tengah, manis) untuk 1-3 gesture
    idx = finger_up(lms, 8, 6)
    mid = finger_up(lms, 12, 10)
    rng = finger_up(lms, 16, 14)
    return int(idx) + int(mid) + int(rng)

def majority_vote(items):
    if not items: return None
    c = Counter(items)
    best, cnt = c.most_common(1)[0]
    return best if cnt > len(items)/2 else None

def overlay_text(img, text):
    if not text: return
    x1,y1,x2,y2 = 20,20,320,70
    cv2.rectangle(img, (x1,y1), (x2,y2), (0,0,0), -1)
    cv2.putText(img, text, (x1+10, y2-15), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (255,255,255), 2)

def speak(engine, text):
    engine.stop()
    engine.say(text)
    engine.runAndWait()
