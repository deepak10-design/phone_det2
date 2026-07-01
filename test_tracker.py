import cv2

from tracker import PersonTracker

tracker = PersonTracker()

cap = cv2.VideoCapture("videos/input.mp4")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    persons, phones = tracker.track(frame)

    print(persons)

    for p in persons:

        x1, y1, x2, y2 = p["bbox"]

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

        cv2.putText(
            frame,
            f"ID {p['id']}",
            (x1, y1-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0,255,0),
            2
        )

    cv2.imshow("Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()