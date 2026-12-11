import os
import subprocess
import urllib.request
import streamlit as st
import cv2
import tempfile
from PIL import Image
from ultralytics import YOLO

st.set_page_config(page_title="AI Pothole Detection", layout="centered")
st.title("AI Pothole Detection System (YOLO11)")

MODEL_URL = "https://github.com/Shruti120506/Pothole_detection/releases/download/v1.0/best.pt"
MODEL_PATH = "best.pt"

@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        with st.spinner("Downloading model weights (first launch only)..."):
            urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
    return YOLO(MODEL_PATH)

model = load_model()
tab1, tab2 = st.tabs(["Image Detection", "Video Detection"])

with tab1:
    img_file = st.file_uploader("Upload Road Photo", type=["jpg", "jpeg", "png"])
    if img_file:
        image = Image.open(img_file)
        results = model(image)[0]
        annotated = cv2.cvtColor(results.plot(), cv2.COLOR_BGR2RGB)
        st.image(annotated, caption="Detected Potholes", use_container_width=True)

with tab2:
    vid_file = st.file_uploader("Upload Road Video (.mp4)", type=["mp4", "mov", "avi"])
    if vid_file:
        tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
        tfile.write(vid_file.read())
        cap = cv2.VideoCapture(tfile.name)
        w, h = int(cap.get(3)), int(cap.get(4))
        fps = cap.get(5) or 25.0
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 1

        # Process every 2nd frame for 2x speedup on CPU
        frame_skip = 2
        out_fps = max(fps / frame_skip, 10.0)

        raw_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
        final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
        out = cv2.VideoWriter(raw_path, cv2.VideoWriter_fourcc(*"mp4v"), out_fps, (w, h))

        progress_bar = st.progress(0, text="Processing video frames...")
        frame_idx = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            if frame_idx % frame_skip == 0:
                annotated_frame = model(frame, imgsz=416, verbose=False)[0].plot()
                out.write(annotated_frame)
            frame_idx += 1
            if frame_idx % 10 == 0:
                progress_bar.progress(min(frame_idx / total_frames, 1.0), text=f"Processed {frame_idx}/{total_frames} frames...")

        cap.release()
        out.release()
        progress_bar.progress(1.0, text="Encoding video for browser playback...")

        subprocess.run(
            ["ffmpeg", "-y", "-i", raw_path, "-vcodec", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", final_path],
            check=True
        )
        progress_bar.empty()

        with open(final_path, "rb") as f:
            video_bytes = f.read()

        st.video(video_bytes)
        st.download_button("Download Detected Video", data=video_bytes, file_name="potholes_detected.mp4", mime="video/mp4")
