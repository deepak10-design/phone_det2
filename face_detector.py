import cv2
import mediapipe as mp
import os


class FaceDetector:

    def __init__(self):

        self.face_detection = mp.solutions.face_detection.FaceDetection(
            model_selection=1,
            min_detection_confidence=0.6
        )

        os.makedirs("faces", exist_ok=True)

        self.face_count = 0

    def save_face(self, image, person_bbox):

        x1, y1, x2, y2 = person_bbox

        person = image[y1:y2, x1:x2]

        if person.size == 0:
            return None

        rgb = cv2.cvtColor(person, cv2.COLOR_BGR2RGB)

        results = self.face_detection.process(rgb)

        if results.detections is None:
            return None

        h, w = person.shape[:2]

        detection = results.detections[0]

        box = detection.location_data.relative_bounding_box

        fx = max(int(box.xmin * w), 0)
        fy = max(int(box.ymin * h), 0)

        fw = int(box.width * w)
        fh = int(box.height * h)

        face = person[fy:fy + fh, fx:fx + fw]

        if face.size == 0:
            return None

        self.face_count += 1

        filename = f"faces/face_{self.face_count}.jpg"

        cv2.imwrite(filename, face)

        return filename