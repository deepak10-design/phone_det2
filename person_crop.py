import cv2

class PersonCrop:

    def crop(self, image, bbox):

        x1, y1, x2, y2 = bbox

        h, w = image.shape[:2]

        x1 = max(0, x1)
        y1 = max(0, y1)

        x2 = min(w, x2)
        y2 = min(h, y2)

        crop = image[y1:y2, x1:x2]

        return crop