import cv2
import config

from tracker import PersonTracker
from phone_logic import PhoneLogic
from mediapipe_detector import MediaPipeDetector

# ==========================================
# CHANGE THIS TO YOUR CCTV RTSP URL
# ==========================================

RTSP_URL = "rtsp://admin:123456@192.168.1.210/live/0/main"

# ==========================================
# Initialize
# ==========================================

tracker = PersonTracker()
logic = PhoneLogic()
mp_detector = MediaPipeDetector()

# ==========================================
# Open CCTV Stream
# ==========================================

cap = cv2.VideoCapture(RTSP_URL)

if not cap.isOpened():
    print("Cannot connect to CCTV Camera")
    exit()

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

# Some CCTV cameras return FPS = 0
if fps == 0:
    fps = 25

print("Connected Successfully")
print("Width :", width)
print("Height:", height)
print("FPS   :", fps)

# ==========================================
# Save Output Video
# ==========================================

fourcc = cv2.VideoWriter_fourcc(*"mp4v")

writer = cv2.VideoWriter(
    config.OUTPUT_VIDEO,
    fourcc,
    fps,
    (width, height)
)

# ==========================================
# Main Loop
# ==========================================

while True:

    ret, frame = cap.read()

    if not ret:
        print("Disconnected from CCTV.")
        break

    # ----------------------------------
    # Detect & Track
    # ----------------------------------

    persons, phones = tracker.track(frame)

    # ----------------------------------
    # Detect Hands
    # ----------------------------------

    hands = mp_detector.detect_hands(frame)

    # ----------------------------------
    # Check Phone Usage
    # ----------------------------------

    results = logic.check_usage(
        persons,
        phones,
        hands
    )

    # ----------------------------------
    # Draw Hand Landmarks
    # ----------------------------------

    for hand in hands:
        for x, y in hand:
            cv2.circle(frame, (x, y), 3, (255, 0, 255), -1)

    # ----------------------------------
    # Draw Phones
    # ----------------------------------

    for phone in phones:

        x1, y1, x2, y2 = phone["bbox"]

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (255, 0, 0),
            2
        )

        cv2.putText(
            frame,
            "PHONE",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 0, 0),
            2
        )

    # ----------------------------------
    # Draw Persons
    # ----------------------------------

    for person in results:

        x1, y1, x2, y2 = person["bbox"]

        person_id = person["id"]

        if person["using_phone"]:
            color = (0, 0, 255)
            label = f"ID {person_id} USING PHONE"
        else:
            color = (0, 255, 0)
            label = f"ID {person_id}"

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            color,
            2
        )

        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            color,
            2
        )

    # ----------------------------------
    # Show Live Feed
    # ----------------------------------

    cv2.imshow("CCTV Phone Usage Detection", frame)

    # ----------------------------------
    # Save Output
    # ----------------------------------

    writer.write(frame)

    # ----------------------------------
    # Quit
    # ----------------------------------

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ==========================================
# Cleanup
# ==========================================

cap.release()
writer.release()
cv2.destroyAllWindows()

print("\nFinished.")
print("Saved:", config.OUTPUT_VIDEO)