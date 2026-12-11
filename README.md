<div align="center">

# 🛣️ AI Pothole Detection System

**Real-time road pothole detection powered by YOLO11 and Streamlit**

[![Streamlit App](https://img.shields.io/badge/Live%20Demo-Open%20Web%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://potholedetection-utafnhdzjao9hvpylvfvwp.streamlit.app)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![YOLO11](https://img.shields.io/badge/Ultralytics-YOLO11-00FFFF?style=for-the-badge)](https://github.com/ultralytics/ultralytics)

</div>

---

## 📌 Overview

An end-to-end computer vision web application built to detect and localise road potholes from both static photographs and video footage. The custom-trained **YOLO11** model (`best.pt`) is hosted via GitHub Releases and dynamically cached on startup for fast inference.

## ✨ Features

| Feature | Description |
| :--- | :--- |
| 🖼️ **Image Detection** | Upload `.jpg`, `.jpeg`, or `.png` road photos for instant bounding-box detection and confidence scores. |
| 🎥 **Video Detection** | Upload `.mp4`, `.mov`, or `.avi` road footage for frame-by-frame analysis, browser-playable H.264 output, and one-click download. |
| ⚡ **Auto-Cached Weights** | Fetches model weights automatically from GitHub Releases on first boot and caches them in memory. |

## 🛠️ Tech Stack

* **Model & Vision:** Ultralytics YOLO11, PyTorch, OpenCV, Pillow
* **Frontend & Hosting:** Streamlit Community Cloud
* **Video Encoding:** FFmpeg (`libx264`)

## 📂 Project Structure

* `app.py` — Streamlit web interface and inference pipeline
* `requirements.txt` — Python package dependencies
* `packages.txt` — System-level Linux packages (`libgl1`, `ffmpeg`)
* `README.md` — Project documentation

## 🚀 Run Locally

1. **Clone the repository**
   ```bash
   git clone [https://github.com/Shruti120506/Pothole_detection.git](https://github.com/Shruti120506/Pothole_detection.git)
   cd Pothole_detection
