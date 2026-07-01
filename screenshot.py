import cv2
import os
from datetime import datetime


class Screenshot:

    def __init__(self):

        os.makedirs("screenshots", exist_ok=True)

    def save(self, image):

        now = datetime.now()

        filename = now.strftime("%Y%m%d_%H%M%S") + ".jpg"

        path = os.path.join("screenshots", filename)

        cv2.imwrite(path, image)

        return path