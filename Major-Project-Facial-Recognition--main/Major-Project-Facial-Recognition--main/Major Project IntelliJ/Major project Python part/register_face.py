import cv2
import face_recognition
import requests
import json

# 1. Get user details from the terminal
print("--- SMART ATTENDANCE: NEW USER REGISTRATION ---")
name = input("Enter your Full Name: ")
mac_address = input("Enter your MAC Address (Use your Router's MAC for testing): ")

# 2. Turn on the camera
print("\nTurning on camera... Please look directly at the lens.")
video_capture = cv2.VideoCapture(0)

while True:
    ret, frame = video_capture.read()
    if not ret:
        break

    cv2.imshow('Registration Camera - Press SPACE to take photo', frame)

    # Wait for the user to press the SPACEBAR (key code 32)
    if cv2.waitKey(1) & 0xFF == 32:
        print("\nSnap! Processing face...")
        
        # Convert to RGB for the AI
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Find faces
        face_locations = face_recognition.face_locations(rgb_frame)
        
        if len(face_locations) == 0:
            print("ERROR: No face found! Please try again and look at the camera.")
            continue
        elif len(face_locations) > 1:
            print("ERROR: Multiple faces found! Please stand alone.")
            continue
            
        # Get the 128-number embedding for the single face
        face_encoding = face_recognition.face_encodings(rgb_frame, face_locations)[0]
        
        # Convert the numpy array into a standard Python list, then into a String
        embedding_string = str(face_encoding.tolist())
        
        # We got the face, break the loop!
        break

# Turn off the camera
video_capture.release()
cv2.destroyAllWindows()

# 3. Send the data to your Java Spring Boot Server
print("\nFace mapped successfully! Sending data to Java database...")

url = "http://localhost:8080/api/users/register"
payload = {
    "fullName": name,
    "embeddingData": embedding_string,
    "devices": [
        {
            "macAddress": mac_address,
            "deviceName": "My Registered Device"
        }
    ]
}

# The requests library acts exactly like Postman!
headers = {'Content-Type': 'application/json'}
response = requests.post(url, data=json.dumps(payload), headers=headers)

if response.status_code == 200:
    print("\nSUCCESS! You are officially registered in the database.")
    print(f"Server Response: {response.json()}")
else:
    print(f"\nFAILED! Server threw an error: {response.status_code}")
    print(response.text)