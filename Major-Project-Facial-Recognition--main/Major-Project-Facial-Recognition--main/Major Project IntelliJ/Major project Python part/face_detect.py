import cv2
import face_recognition

# Turn on the camera
video_capture = cv2.VideoCapture(0)
print("Scanning for faces... Press 'q' to quit.")

while True:
    # Grab a single frame
    ret, frame = video_capture.read()
    if not ret:
        break

    # Make the image smaller to process it faster (1/4 size)
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    
    # OpenCV uses BGR colors, but face_recognition needs RGB. We have to convert it.
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    # MAGIC STEP 1: Find all the faces in this current frame
    face_locations = face_recognition.face_locations(rgb_small_frame)
    
    # MAGIC STEP 2: Calculate the 128-number embedding for each face found
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    # Loop through every face detected on screen
    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
        # Scale the coordinates back up to full size
        top *= 4
        right *= 4
        bottom *= 4
        left *= 4

        # Draw a green box around the face
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        
        # Draw a label below the face
        cv2.rectangle(frame, (left, bottom - 35), (right, bottom), (0, 255, 0), cv2.FILLED)
        cv2.putText(frame, "Face Found!", (left + 6, bottom - 6), cv2.FONT_HERSHEY_DUPLEX, 0.7, (255, 255, 255), 1)

        # Print the first 3 numbers of your embedding array to the terminal
        print(f"Embedding generated! Starts with: {face_encoding[:3]}")

    # Show the video feed
    cv2.imshow('Smart Attendance - Face Tracker', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()