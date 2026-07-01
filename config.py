import os

# ==============================
# YOLO Model
# ==============================

MODEL_PATH = "best.pt"

CONFIDENCE = 0.40

PERSON_CLASS = "person"
PHONE_CLASS = "phone"

# ==============================
# Paths
# ==============================

IMAGE_PATH = "images/test.jpg"

VIDEO_PATH = "videos/input1.mp4"

OUTPUT_IMAGE = "output/result.jpg"

OUTPUT_VIDEO = "output/output.mp4"

FACE_FOLDER = "faces"

SCREENSHOT_FOLDER = "screenshots"

DATABASE_PATH = "database/phone_usage.db"

# ==============================
# Auto Create Folder
# ==============================

os.makedirs("output", exist_ok=True)
os.makedirs("faces", exist_ok=True)
os.makedirs("screenshots", exist_ok=True)
os.makedirs("database", exist_ok=True)
os.makedirs("videos", exist_ok=True)
os.makedirs("images", exist_ok=True)