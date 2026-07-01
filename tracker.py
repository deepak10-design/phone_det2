from ultralytics import YOLO
import config


class PersonTracker:

    def __init__(self):
        self.model = YOLO(config.MODEL_PATH)

    def track(self, frame):

        results = self.model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            conf=config.CONFIDENCE,
            verbose=False
        )[0]

        persons = []
        phones = []

        if results.boxes is None:
            return persons, phones

        for box in results.boxes:

            cls = int(box.cls[0])
            label = self.model.names[cls]
            conf = float(box.conf[0])

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            track_id = -1
            if box.id is not None:
                track_id = int(box.id[0])

            detection = {
                "id": track_id,
                "bbox": (x1, y1, x2, y2),
                "confidence": conf
            }

            if label == config.PERSON_CLASS:
                persons.append(detection)

            elif label == config.PHONE_CLASS:
                phones.append(detection)

        return persons, phones