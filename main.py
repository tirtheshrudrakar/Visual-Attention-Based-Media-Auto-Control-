import cv2
import mediapipe as mp
import time
import os

cap = cv2.VideoCapture(0)

mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(refine_landmarks=True)

look_away_time= 2.0
return_time = 0.1
last_attention = time.time()
paused = False

def toggle_play_pause():
    os.system("""osascript -e 'tell application "System Events" to key code 49'""")

def is_attentive(landmarks):
    left = landmarks[33].x
    right = landmarks[263].x
    nose = landmarks[1].x
    center = (left + right) / 2
    return abs(nose - center) < 0.015

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

    attentive = False
    if result.multi_face_landmarks:
        attentive = is_attentive(result.multi_face_landmarks[0].landmark)

    now = time.time()

    if attentive:
        if paused and now - last_attention > return_time:
            toggle_play_pause()
            paused = False
            
        last_attention = now
    else:
        if not paused and now - last_attention > look_away_time:
            toggle_play_pause()
            paused = True
            

    cv2.imshow("Webcam", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
