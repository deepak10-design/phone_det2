import cv2
import config

from tracker import PersonTracker
from phone_logic import PhoneLogic
from mediapipe_detector import MediaPipeDetector


# -----------------------------------
# Initialize
# -----------------------------------

tracker = PersonTracker()
logic = PhoneLogic()
mp_detector = MediaPipeDetector()

# -----------------------------------
# Open Video
# -----------------------------------

cap = cv2.VideoCapture(config.VIDEO_PATH)

if not cap.isOpened():
    print("Cannot open video.")
    exit()

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

print("Width :", width)
print("Height:", height)
print("FPS   :", fps)

# -----------------------------------
# Output Video
# -----------------------------------

fourcc = cv2.VideoWriter_fourcc(*"mp4v")

writer = cv2.VideoWriter(
    config.OUTPUT_VIDEO,
    fourcc,
    fps,
    (width, height)
)

# -----------------------------------
# Process Video
# -----------------------------------

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # -------------------------------
    # Track Persons and Phones
    # -------------------------------

    persons, phones = tracker.track(frame)

    # -------------------------------
    # Detect Hands
    # -------------------------------

    hands = mp_detector.detect_hands(frame)

    # -------------------------------
    # Check Phone Usage
    # -------------------------------

    results = logic.check_usage(
        persons,
        phones,
        hands
    )

    # -------------------------------
    # Draw Hand Points
    # -------------------------------

    for hand in hands:

        for x, y in hand:

            cv2.circle(
                frame,
                (x, y),
                3,
                (255, 0, 255),
                -1
            )

    # -------------------------------
    # Draw Phones
    # -------------------------------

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
            0.7,
            (255, 0, 0),
            2
        )

    # -------------------------------
    # Draw Persons
    # -------------------------------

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

    # -------------------------------
    # Display
    # -------------------------------

    cv2.imshow("Phone Usage Detection", frame)

    # -------------------------------
    # Save Output
    # -------------------------------

    writer.write(frame)

    # -------------------------------
    # Exit
    # -------------------------------

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

# -----------------------------------
# Release
# -----------------------------------

cap.release()
writer.release()

cv2.destroyAllWindows()

print("\nVideo Saved Successfully!")
print(config.OUTPUT_VIDEO)