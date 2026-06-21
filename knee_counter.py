import cv2
import mediapipe as mp
import numpy as np

def calculate_angle(a, b, c):

    a=np.array(a)
    b=np.array(b)
    c=np.array(c)

    radians=np.arctan2(
        c[1]-b[1],
        c[0]-b[0]
    )-np.arctan2(
        a[1]-b[1],
        a[0]-b[0]
    )

    angle=np.abs(radians*180/np.pi)

    if angle>180:
        angle=360-angle

    return angle


mp_pose=mp.solutions.pose
mp_draw=mp.solutions.drawing_utils

pose=mp_pose.Pose(
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

counter=0
stage=None

cap=cv2.VideoCapture(0)

while True:

    success,frame=cap.read()

    if not success:
        break

    rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

    results=pose.process(rgb)

    if results.pose_landmarks:

        landmarks=results.pose_landmarks.landmark

        try:

            hip=[
                landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].x,
                landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].y
            ]

            knee=[
                landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].x,
                landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].y
            ]

            ankle=[
                landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].x,
                landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].y
            ]

            angle=calculate_angle(
                hip,
                knee,
                ankle
            )


            if angle > 160:

                stage="Up"

            elif angle < 90 and stage=="Up":

                stage="Down"
                counter +=1


            if angle > 160:

                feedback = "Stand Straight"
                recommendation = "Bend your knees slowly and start squatting."

            elif angle > 90:

                feedback = "Go Lower"
                recommendation = "Try to lower your hips further."

            else:

                feedback = "Good Posture"
                recommendation = "Great! Maintain this knee angle."


            cv2.putText(
                frame,
                f"Knee Angle: {int(angle)}",
                (20,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

            cv2.putText(
                frame,
                f"Squats: {counter}",
                (20,100),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255,0,0),
                2
            )

            cv2.putText(
                frame,
                f"Stage: {stage}",
                (20,150),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,0,255),
                2
            )

            cv2.putText(
                frame,
                f"Feedback: {feedback}",
                (20,200),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,255),
                2
            )

            cv2.putText(
                frame,
                f"AI: {recommendation}",
                (20,250),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (255,255,0),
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
        "AI Physiotherapy Assistant - Squat Counter",
        frame
    )


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()