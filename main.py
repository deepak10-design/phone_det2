import cv2
from datetime import datetime

from detector import PhoneDetector
from phone_logic import PhoneLogic
from face_detector import FaceDetector
from screenshot import Screenshot
from database import Database

# =====================================
# Load Modules
# =====================================

detector = PhoneDetector()
logic = PhoneLogic()
face_detector = FaceDetector()
screenshot = Screenshot()
db = Database()

# =====================================
# Read Image
# =====================================

image_path = "images/test.jpg"

image = cv2.imread(image_path)

if image is None:
    print("Image not found!")
    exit()

# Keep a copy for screenshot saving
original_image = image.copy()

# =====================================
# Detect
# =====================================

persons, phones = detector.detect(image)

results = logic.check_usage(persons, phones)

event_saved = False

# =====================================
# Draw Phones
# =====================================

for phone in phones:

    x1, y1, x2, y2 = phone["bbox"]

    cv2.rectangle(image, (x1, y1), (x2, y2), (255, 0, 0), 2)

    cv2.putText(
        image,
        "PHONE",
        (x1, y1 - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 0, 0),
        2
    )

# =====================================
# Draw Persons
# =====================================

for person in results:

    x1, y1, x2, y2 = person["bbox"]

    confidence = person["confidence"]

    if person["using_phone"]:

        color = (0, 0, 255)
        label = "USING PHONE"

        # -----------------------------
        # Save Face
        # -----------------------------

        face_path = face_detector.save_face(
            original_image,
            person["bbox"]
        )

        # -----------------------------
        # Save Screenshot (only once)
        # -----------------------------

        if not event_saved:
            screenshot_path = screenshot.save(original_image)
            event_saved = True
        else:
            screenshot_path = ""

        # -----------------------------
        # Save Database
        # -----------------------------

        now = datetime.now()

        db.insert(
            date=now.strftime("%Y-%m-%d"),
            time=now.strftime("%H:%M:%S"),
            face_path=face_path if face_path else "",
            screenshot_path=screenshot_path,
            confidence=confidence,
            status="USING PHONE",
            camera="Image Test"
        )

    else:

        color = (0, 255, 0)
        label = "PERSON"

    cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)

    cv2.putText(
        image,
        label,
        (x1, y1 - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        color,
        2
    )

# =====================================
# Save Output
# =====================================

output_path = "output/result.jpg"

cv2.imwrite(output_path, image)

print("Output saved:", output_path)

# =====================================
# Show Image
# =====================================

cv2.imshow("Phone Usage Detection", image)

cv2.waitKey(0)

cv2.destroyAllWindows()

db.close()