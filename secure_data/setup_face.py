import cv2
import os

# 1. Setup Folder
folder = "secure_data"
if not os.path.exists(folder):
    os.makedirs(folder)

cam = cv2.VideoCapture(0)

print("📸 FACE SETUP: Look at the camera. Press 'S' to Save your Face ID.")

while True:
    ret, frame = cam.read()
    if not ret:
        print("Failed to grab frame")
        break
        
    # Draw a guide box so you position your face correctly
    height, width, _ = frame.shape
    cv2.rectangle(frame, (width//4, height//4), (3*width//4, 3*height//4), (0, 255, 0), 2)
    cv2.putText(frame, "Press 'S' to Save Face", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    
    cv2.imshow("Register Face", frame)

    key = cv2.waitKey(1)
    if key == ord('s'):
        # Save the image
        img_name = os.path.join(folder, "user_face.jpg")
        cv2.imwrite(img_name, frame)
        print(f"✅ Face saved successfully at {img_name}!")
        break
    elif key == ord('q'):
        print("Setup cancelled.")
        break

cam.release()
cv2.destroyAllWindows()