import cv2

# Initialize the webcam. '0' is usually the built-in laptop camera.
video_capture = cv2.VideoCapture(0)

print("Attempting to turn on the webcam... Press 'q' in the video window to quit.")

while True:
    # Grab a single frame of video
    ret, frame = video_capture.read()
    
    # If the camera didn't return a frame, something is wrong
    if not ret:
        print("Failed to grab frame. Is your webcam being used by another app?")
        break

    # Show the live video feed in a window
    cv2.imshow('Smart Attendance Camera', frame)

    # Listen for the 'q' key on the keyboard to safely quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Turn off the camera and close the window
video_capture.release()
cv2.destroyAllWindows()
print("Camera closed successfully.")