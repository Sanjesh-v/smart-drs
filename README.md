# 🏏 Smart DRS: AI-Powered Cricket Decision Review System

An AI-powered cricket Decision Review System (DRS) that automates LBW decision analysis using Computer Vision, Object Detection, Ball Tracking, and Trajectory Prediction techniques.

The system processes cricket delivery videos, detects and tracks the ball, predicts its future trajectory, and determines whether the ball would have hit the stumps, providing an automated **OUT / NOT OUT** decision.

---

## 🚀 Features

- 🎯 Ball Detection using YOLOv8
- 📍 Ball Tracking using Kalman Filter
- 📈 Trajectory Prediction using Polynomial Curve Fitting
- 🏏 Virtual Stump Modeling
- 🦅 Hawk-Eye Style Visualization
- ⚡ Automated LBW Decision Engine
- 🎥 Video-Based Analysis Pipeline

---

## 🛠️ Tech Stack

### Computer Vision
- OpenCV
- YOLOv8

### Machine Learning
- Ultralytics YOLO

### Data Processing
- NumPy
- SciPy

### Visualization
- OpenCV Drawing Utilities
- Matplotlib

### Backend
- Python

---

## 📂 Project Structure

```text
smart-drs/


├── datasets/
│   ├── sample.mp4
│   └── cricket-ball/
│
├── detection/
│   ├── detector.py
│   └── tracker.py
│
├── prediction/
│   ├── trajectory.py
│   ├── lbw.py
│   └── speed.py
│
├── models/
│   └── best.pt
│
├── test_detection.py
├── test_tracking.py
├── test_hawkeye.py
├── test_drs.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ System Architecture

```text
Cricket Video
      │
      ▼
YOLO Ball Detection
      │
      ▼
Kalman Filter Tracking
      │
      ▼
Trajectory Prediction
      │
      ▼
Virtual Stump Model
      │
      ▼
LBW Decision Engine
      │
      ▼
OUT / NOT OUT
```

---

## 🔍 Workflow

### 1. Ball Detection

The system uses a custom-trained YOLOv8 model to detect the cricket ball in each frame of the input video.

### 2. Ball Tracking

Detected ball positions are passed through a Kalman Filter to generate a smooth and reliable trajectory.

### 3. Trajectory Prediction

A polynomial curve is fitted on the tracked ball positions to estimate the future path of the delivery.

### 4. LBW Decision Analysis

The predicted trajectory is evaluated against a virtual stump model to determine whether the ball would have hit the wickets.

### 5. Hawk-Eye Visualization

Historical and predicted ball paths are displayed to provide a Hawk-Eye style decision support system.

---

## 📸 Results

### Ball Detection

- Detects cricket ball in broadcast footage using YOLOv8.
- Generates accurate bounding boxes around the ball.

### Ball Tracking

- Tracks ball movement across consecutive frames.
- Reduces noise using Kalman filtering.

### Trajectory Prediction

- Predicts future ball path using polynomial regression.
- Visualizes projected impact point.

### Decision Engine

Outputs:

```text
OUT
```

or

```text
NOT OUT
```

based on predicted stump impact.

---

## 🧪 Installation

Clone the repository:

```bash
git clone https://github.com/Sanjesh-v/smart-drs.git

cd smart-drs
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Test Ball Detection

```bash
python test_detection.py
```

### Test Ball Tracking

```bash
python test_tracking.py
```

### Test Hawk-Eye Visualization

```bash
python test_hawkeye.py
```

### Run Complete DRS Pipeline

```bash
python test_drs.py
```

---

## 📊 Sample Output

```text
Input Video
      │
      ▼
Ball Detected
      │
      ▼
Trajectory Predicted
      │
      ▼
Stump Impact Analysis
      │
      ▼
Decision: OUT
```

---

## 🎯 Future Improvements

- Automatic Stump Detection
- Confidence Scoring
- Ball Speed Estimation
- Swing Analysis
- 3D Hawk-Eye Visualization
- FastAPI Backend
- React Dashboard
- Real-Time Video Processing

---

## 👨‍💻 Author

Developed as a Sports Analytics and Computer Vision project exploring the application of AI in cricket decision-making systems.

