import cv2
import mediapipe as mp
import math


class MediaPipeDetector:

    def __init__(self):

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

    def detect_hands(self, image):

        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        results = self.hands.process(rgb)

        hand_points = []

        if results.multi_hand_landmarks:

            h, w, _ = image.shape

            for hand in results.multi_hand_landmarks:

                points = []

                for lm in hand.landmark:

                    x = int(lm.x * w)
                    y = int(lm.y * h)

                    points.append((x, y))

                hand_points.append(points)

        return hand_points

    def phone_near_hand(self, phone_box, hands, threshold=80):

        x1, y1, x2, y2 = phone_box

        phone_x = (x1 + x2) // 2
        phone_y = (y1 + y2) // 2

        for hand in hands:

            for point in hand:

                distance = math.sqrt(
                    (phone_x - point[0]) ** 2 +
                    (phone_y - point[1]) ** 2
                )

                if distance < threshold:
                    return True

        return False