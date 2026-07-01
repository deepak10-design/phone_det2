import cv2

from detector import PhoneDetector

# Load your trained model
detector = PhoneDetector("best.pt")

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera")
    exit()

while True:

    ret, frame = cap.read()

    if not ret:
        break

    persons, phones = detector.detect(frame)

    # Draw persons
    for person in persons:

        x1, y1, x2, y2 = person["bbox"]

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

        cv2.putText(frame,
                    "PERSON",
                    (x1, y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0,255,0),
                    2)

    # Draw phones
    for phone in phones:

        x1, y1, x2, y2 = phone["bbox"]

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0,0,255), 2)

        cv2.putText(frame,
                    "PHONE",
                    (x1, y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0,0,255),
                    2)

    cv2.imshow("Phone Detection", frame)

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()