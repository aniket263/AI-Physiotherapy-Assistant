# AI Physiotherapy Assistant

## Overview

AI Physiotherapy Assistant is a computer vision based application that helps users perform physiotherapy and fitness exercises with real-time feedback. The system uses MediaPipe Pose and OpenCV to detect body landmarks, calculate joint angles, count repetitions, analyze posture, and provide exercise recommendations.

## Features

* Full Body Pose Detection
* Bicep Curl Counter
* Squat Counter
* Shoulder Raise Counter
* Joint Angle Calculation
* Real-Time Posture Feedback
* AI Exercise Recommendation
* Workout History Storage (CSV)
* Dashboard with Charts
* Exercise Selection Menu

## Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* Pandas
* Streamlit

## Project Structure

```text
AI Physiotherapy Assistant
│── app.py
│── main.py
│── knee_counter.py
│── shoulder_counter.py
│── save_history.py
│── history.csv
│── dashboard.py
│── README.md
```

## Installation

1. Clone the repository.
2. Install dependencies:

```bash
pip install opencv-python mediapipe==0.10.14 numpy pandas streamlit
```

3. Run:

```bash
py -3.12 app.py
```

## Future Scope

* Additional physiotherapy exercises
* Personalized exercise recommendations
* Cloud database integration
* Mobile application support
