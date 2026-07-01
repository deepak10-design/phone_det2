# AI CCTV Phone Usage Detection System

## Overview

The AI CCTV Phone Usage Detection System is a computer vision project that detects people using mobile phones from images, videos, and live CCTV (RTSP) streams. The system uses a custom-trained YOLO model to detect persons and mobile phones, determines whether a person is using a phone, captures screenshots and faces, and stores all detected events in a SQLite database.

---

# Features

* Real-time phone usage detection
* Image detection
* Video detection
* Live CCTV (RTSP) detection
* Custom YOLO model support
* Automatic face extraction
* Automatic screenshot capture
* SQLite database logging
* Output image and video generation
* Modular Python architecture
* Easy configuration using config.py

---

# Project Structure

```
project/
│
├── detector.py
├── phone_logic.py
├── face_detector.py
├── screenshot.py
├── database.py
├── config.py
├── main.py
├── video.py
├── cctv.py
├── best.pt
├── requirements.txt
│
├── images/
├── videos/
├── output/
├── faces/
├── screenshots/
└── database/
```

---

# Technologies Used

* Python 3.11
* OpenCV
* Ultralytics YOLO
* SQLite
* NumPy
* MediaPipe (Optional)
* Haar Cascade Face Detection

---

# System Workflow

```
Input Image / Video / CCTV
            │
            ▼
     YOLO Object Detection
            │
     ┌──────┴──────┐
     │             │
 Detect Person  Detect Phone
     │             │
     └──────┬──────┘
            ▼
     Phone Usage Logic
            │
     ┌──────┴────────────┐
     │                   │
Save Face          Save Screenshot
     │                   │
     └──────┬────────────┘
            ▼
      Store in SQLite
            │
            ▼
      Display Results
```

---

# Detection Logic

The system detects:

* Person
* Mobile Phone

A person is classified as **USING PHONE** when the detected phone belongs to the person's bounding box according to the implemented phone association logic.

---

# Database

Database File

```
database/phone_usage.db
```

Table

```
phone_usage
```

Columns

* id
* date
* time
* face_path
* screenshot_path
* confidence
* status
* camera

---

# Installation

## Clone Repository

```
git clone https://github.com/yourusername/phone-usage-detection.git

cd phone-usage-detection
```

## Create Virtual Environment

Windows

```
python -m venv venv

venv\Scripts\activate
```

Linux

```
python3 -m venv venv

source venv/bin/activate
```

---

## Install Requirements

```
pip install -r requirements.txt
```

---

# Download Model

Place your trained YOLO model inside the project folder.

Example

```
best.pt
```

Update the model path in

```
config.py
```

---

# Configuration

Open

```
config.py
```

Update

* MODEL_PATH
* CONFIDENCE
* IMAGE_PATH
* VIDEO_PATH
* RTSP_URL
* OUTPUT_VIDEO
* OUTPUT_IMAGE

---

# Running the Project

## Test on Image

```
python main.py
```

---

## Test on Video

```
python video.py
```

---

## Test on Live CCTV

```
python cctv.py
```

---

# Output

The project automatically generates

```
output/result.jpg
output/output.mp4
faces/
screenshots/
database/phone_usage.db
```

---

# Requirements

Main Python Libraries

* ultralytics
* opencv-python
* numpy
* mediapipe (optional)
* pillow
* sqlite3

Install using

```
pip install -r requirements.txt
```

---

# Future Improvements

* ByteTrack integration
* DeepSORT integration
* RF-DETR support
* Face Recognition
* Employee Attendance
* Multi-Camera Support
* Flask Web Dashboard
* Streamlit Dashboard
* Email Alerts
* SMS Alerts
* Telegram Notifications
* Cloud Database
* GPU Optimization

---

# Applications

* Schools
* Colleges
* Examination Halls
* Offices
* Factories
* Hospitals
* Shopping Malls
* Libraries
* Government Buildings
* Public Surveillance

---

# Author

Deepak

AI Phone Usage Detection System

Built using Python, OpenCV, and Ultralytics YOLO.

---

# License

This project is intended for educational and research purposes.

Feel free to modify and improve the system according to your requirements.
