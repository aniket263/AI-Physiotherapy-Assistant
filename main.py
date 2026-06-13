import cv2
import mediapipe as mp
import numpy as np

# Function to calculate angle
def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(
        c[1] - b[1],
        c[0] - b[0]
    ) - np.arctan2(
        a[1] - b[1],
        a[0] - b[0]
    )

    angle = np.abs(radians * 180.0 / np.pi)

    if angle > 180:
        angle = 360 - angle

    return angle


# MediaPipe Pose
mp_pose = mp.solutions.pose
mp_draw = mp.solutions.drawing_utils

pose = mp_pose.Pose(
    static_image_mode=False,
    model_complexity=1,
    smooth_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Webcam
cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = pose.process(rgb)

    if results.pose_landmarks:

        landmarks = results.pose_landmarks.landmark

        try:
            shoulder = [
                landmarks[
                    mp_pose.PoseLandmark.RIGHT_SHOULDER.value
                ].x,

                landmarks[
                    mp_pose.PoseLandmark.RIGHT_SHOULDER.value
                ].y
            ]

            elbow = [
                landmarks[
                    mp_pose.PoseLandmark.RIGHT_ELBOW.value
                ].x,

                landmarks[
                    mp_pose.PoseLandmark.RIGHT_ELBOW.value
                ].y
            ]

            wrist = [
                landmarks[
                    mp_pose.PoseLandmark.RIGHT_WRIST.value
                ].x,

                landmarks[
                    mp_pose.PoseLandmark.RIGHT_WRIST.value
                ].y
            ]

            angle = calculate_angle(
                shoulder,
                elbow,
                wrist
            )

            cv2.putText(
                frame,
                f"Elbow Angle: {int(angle)}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        except:
            pass

        mp_draw.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

    cv2.imshow(
        "AI Physiotherapy Assistant",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()