import cv2
import os
import time
from datetime import datetime

SNAPSHOT_DIR = "snapshots"
DETECTION_INTERVAL = 5

os.makedirs(SNAPSHOT_DIR, exist_ok=True)

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def simulate_motion():
    print(f"\n📡 Motion detected at {datetime.now().strftime('%H:%M:%S')}")
    detect_and_alert()

def detect_and_alert():
    cap = cv2.VideoCapture(0)
    time.sleep(2)

    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to access webcam.")
        cap.release()
        return

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    if len(faces) == 0:
        print("⚠️ No face detected.")
    else:
        print(f"😮 {len(faces)} face(s) detected!")

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)


        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(SNAPSHOT_DIR, f"snapshot_{timestamp}.jpg")
        cv2.imwrite(filename, frame)
        print(f"📸 Snapshot saved: {filename}")
        print("🚨 Alert: Motion + Face detected! (send notification here)")

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    print("🔒 Smart Security System (Face Detection Only) Started")
    try:
        while True:
            simulate_motion()
            time.sleep(DETECTION_INTERVAL)
    except KeyboardInterrupt:
        print("\n🛑 Security System Stopped")



