from database import Database

db = Database()

db.insert(
    date="2026-06-30",
    time="10:30:00",
    face_path="faces/face_1.jpg",
    screenshot_path="screenshots/img1.jpg",
    confidence=0.95,
    status="USING PHONE",
    camera="Camera 1"
)

print(db.fetch_all())

db.close()