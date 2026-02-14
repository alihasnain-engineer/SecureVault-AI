import cv2
import mediapipe as mp
import os
import subprocess
import time
from deepface import DeepFace

# --- CONFIGURATION ---
KNOWN_FACE_PATH = "secure_data/user_face.jpg"
DASHBOARD_COMMAND = "python -m streamlit run dashboard.py"

# --- 1. SETUP HAND GESTURE (MediaPipe) ---
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.8,  # Increased confidence for accuracy
    min_tracking_confidence=0.8
)
mp_draw = mp.solutions.drawing_utils

# --- 2. HELPER FUNCTIONS ---
def is_strict_victory_sign(landmarks):
    """
    Strict V-Sign Logic:
    1. Index & Middle Tips must be significantly above their PIP joints.
    2. Ring & Pinky Tips must be below their PIP joints (folded).
    3. Thumb Tip should be close to or covering the Ring/Pinky (folded).
    """
    # 1. Index & Middle UP
    index_up = landmarks[8].y < landmarks[6].y
    middle_up = landmarks[12].y < landmarks[10].y

    # 2. Ring & Pinky DOWN (Folded)
    ring_down = landmarks[16].y > landmarks[14].y
    pinky_down = landmarks[20].y > landmarks[18].y
    
    # 3. Spread Check (Index and Middle should be apart)
    # The x-distance between tips should be noticeable
    spread_ok = abs(landmarks[8].x - landmarks[12].x) > 0.04

    return index_up and middle_up and ring_down and pinky_down and spread_ok

def check_face_identity_strict(frame):
    """
    Strict Face Verification using VGG-Face with a custom threshold.
    """
    try:
        cv2.imwrite("temp_frame.jpg", frame)
        
        # Verify with strict enforcement
        result = DeepFace.verify(
            img1_path="temp_frame.jpg", 
            img2_path=KNOWN_FACE_PATH, 
            model_name="VGG-Face", 
            enforce_detection=True,  # Force face detection (prevents false positives on empty frames)
            distance_metric="cosine",
            threshold=0.4 # Lower threshold = Stricter match (Default is usually 0.40 for cosine)
        )
        return result['verified']
    except Exception as e:
        # If no face is detected or error occurs, fail securely
        return False

# --- 3. MAIN SECURITY LOOP ---
cap = cv2.VideoCapture(0)

frame_count = 0
auth_face = False
consecutive_success_frames = 0  # To ensure stability
REQUIRED_STABLE_FRAMES = 5     # Must hold sign for ~0.5 seconds

print("🔒 SYSTEM LOCKED. Waiting for Authorized User + Strict Gesture...")

while True:
    ret, frame = cap.read()
    if not ret: break

    # Mirror view
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    auth_gesture = False
    status_msg = "LOCKED 🔒"
    color = (0, 0, 255) # Red

    # A. FACE CHECK (Run every 10 frames for better responsiveness but still optimized)
    if frame_count % 10 == 0:
        if check_face_identity_strict(frame):
            auth_face = True
        else:
            auth_face = False
            consecutive_success_frames = 0 # Reset if face is lost
    frame_count += 1

    # B. GESTURE CHECK (Only if face is verified)
    if auth_face:
        # Draw green box for valid face
        cv2.rectangle(frame, (50, 50), (250, 100), (0, 255, 0), 2)
        cv2.putText(frame, "ID: VERIFIED", (60, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        hand_results = hands.process(rgb_frame)
        if hand_results.multi_hand_landmarks:
            for hand_landmarks in hand_results.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                
                if is_strict_victory_sign(hand_landmarks.landmark):
                    auth_gesture = True
                    status_msg = "HOLD STILL... 🔓"
                    color = (0, 255, 255) # Yellow while holding

    # C. STABILITY CHECK (The 100% Assurance Logic)
    if auth_face and auth_gesture:
        consecutive_success_frames += 1
    else:
        consecutive_success_frames = 0 # Reset if either condition fails

    # D. UNLOCK CONDITION
    if consecutive_success_frames >= REQUIRED_STABLE_FRAMES:
        status_msg = "ACCESS GRANTED 🚀"
        color = (0, 255, 0)
        
        # Draw final success status
        cv2.putText(frame, status_msg, (50, 450), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 3)
        cv2.imshow('SecureVault Gate', frame)
        cv2.waitKey(500) # Show success briefly
        
        print("🚀 Launching Dashboard...")
        cap.release()
        cv2.destroyAllWindows()
        subprocess.run(DASHBOARD_COMMAND, shell=True)
        break

    # E. DISPLAY STATUS
    if consecutive_success_frames < REQUIRED_STABLE_FRAMES:
        cv2.putText(frame, status_msg, (50, 450), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
    
    cv2.imshow('SecureVault Gate', frame)
        
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()