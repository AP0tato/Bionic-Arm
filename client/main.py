import mediapipe as mp
import cv2
import sys

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path='hand_landmarker.task'),
    running_mode=VisionRunningMode.IMAGE,
    num_hands=1,
    min_hand_detection_confidence=0.7,
    min_tracking_confidence=0.5
)

TIPS = [4, 8, 12, 16, 20]

# Command labels for each finger count
COMMANDS = {
    -1: ("No Hand", (100, 100, 100)),
    0:  ("GRIP CLOSE",  (0,   0,   255)),
    1:  ("ELBOW UP",    (0,   165, 255)),
    2:  ("ELBOW DOWN",  (0,   255, 255)),
    3:  ("BASE LEFT",   (0,   255, 0  )),
    4:  ("BASE RIGHT",  (255, 165, 0  )),
    5:  ("GRIP OPEN",   (255, 0,   0  )),
}

def count_fingers(landmarks):
    count = 0
    if landmarks[4].x < landmarks[3].x:
        count += 1
    for tip in TIPS[1:]:
        if landmarks[tip].y < landmarks[tip - 2].y:
            count += 1
    return count

def draw_info_box(frame, fingers):
    label, color = COMMANDS.get(fingers, ("Unknown", (255,255,255)))

    # Box background
    box_x, box_y = 10, 10
    box_w, box_h = 300, 100
    overlay = frame.copy()
    cv2.rectangle(overlay, (box_x, box_y),
                  (box_x + box_w, box_y + box_h),
                  (30, 30, 30), -1)
    cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)

    # Coloured left bar
    cv2.rectangle(frame, (box_x, box_y),
                  (box_x + 8, box_y + box_h), color, -1)

    # Finger count (big number)
    count_str = str(fingers) if fingers >= 0 else "-"
    cv2.putText(frame, count_str,
                (box_x + 20, box_y + 72),
                cv2.FONT_HERSHEY_SIMPLEX, 2.8, color, 4)

    # Command label
    cv2.putText(frame, label,
                (box_x + 80, box_y + 45),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    # "fingers" sub-label
    sub = "fingers" if fingers != 1 else "finger"
    cv2.putText(frame, sub,
                (box_x + 80, box_y + 75),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (180, 180, 180), 1)

def draw_landmarks(frame, landmarks):
    h, w = frame.shape[:2]
    # Draw connections
    connections = [
        (0,1),(1,2),(2,3),(3,4),        # thumb
        (0,5),(5,6),(6,7),(7,8),        # index
        (0,9),(9,10),(10,11),(11,12),   # middle
        (0,13),(13,14),(14,15),(15,16), # ring
        (0,17),(17,18),(18,19),(19,20), # pinky
        (5,9),(9,13),(13,17)            # palm
    ]
    points = [(int(lm.x * w), int(lm.y * h)) for lm in landmarks]
    for a, b in connections:
        cv2.line(frame, points[a], points[b], (200, 200, 200), 2)
    # Draw joint dots
    for i, (cx, cy) in enumerate(points):
        is_tip = i in TIPS
        cv2.circle(frame, (cx, cy),
                   8 if is_tip else 5,
                   (0, 255, 0) if is_tip else (255, 255, 255), -1)
        
def find_camera(name_hint="iPhone"):
    # Try indices and pick the one matching the hint
    for i in range(5):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            # AVFoundation backend on Mac exposes device name
            backend = cap.getBackendName()
            print(f"Index {i}: backend={backend}")
            cap.release()

def main():
    # find_camera()
    
    CAMERA = 0
    
    for i in range(len(sys.argv)):
        if(sys.argv[i] == "-c"):
            if(i + 1 < len(sys.argv)):
                i += 1
                CAMERA = int(sys.argv[i])
                
    
                
    cap = cv2.VideoCapture(CAMERA)
    with HandLandmarker.create_from_options(options) as landmarker:
        fingers = -1
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            result = landmarker.detect(mp_image)

            if result.hand_landmarks:
                landmarks = result.hand_landmarks[0]
                fingers = count_fingers(landmarks)
                draw_landmarks(frame, landmarks)
                print(fingers, flush=True)
            else:
                fingers = -1
                print(-1, flush=True)

            draw_info_box(frame, fingers)
            cv2.imshow("Gesture Control — Bionic Arm", frame)
            if cv2.waitKey(1) == ord('q'):
                break
            
    cap.release()
    cv2.destroyAllWindows()
            
if __name__ == "__main__":
    main()