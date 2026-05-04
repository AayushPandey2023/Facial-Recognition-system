import cv2
import face_recognition
import requests
import numpy as np

# 1. Load the database 
print("Syncing with Java Database...")
response = requests.get("http://localhost:8080/api/users")
data = response.json()

# --- DEBUG PRINT ---
print(f"RAW DATA FROM SERVER: {data}")
# -------------------

all_users = data if isinstance(data, list) else [data]

known_face_encodings = []
known_face_ids = []
known_names = []

for user in all_users:
    # Check if 'fullName' and 'embeddingData' exist exactly like this
    name = user.get('fullName') or user.get('fullname')
    embedding = user.get('embeddingData') or user.get('embedding_data')
    
    if name and embedding:
        try:
            clean_string = embedding.replace('[', '').replace(']', '')
            encoding = np.fromstring(clean_string, sep=',', dtype=float)
            
            if len(encoding) == 128:
                known_face_encodings.append(encoding)
                known_face_ids.append(user.get('id'))
                known_names.append(name)
                print(f"Successfully loaded: {name}")
        except Exception as e:
            print(f"Error parsing embedding for {name}: {e}")
    else:
        print(f"Skipping a record because keys were missing. Keys found: {list(user.keys())}")

print(f"Sync complete! {len(known_names)} students loaded.")

# 2. Start the Live Scanner
video_capture = cv2.VideoCapture(0)

while True:
    ret, frame = video_capture.read()
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    for face_encoding in face_encodings:
        # Compare the face on camera to the faces in our database
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.5)
        
        if True in matches:
            first_match_index = matches.index(True)
            user_id = known_face_ids[first_match_index]
            user_name = known_names[first_match_index]

            print(f"Recognized: {user_name}! Verifying network...")

            # 3. Factor 2: Ask Java to verify the MAC address
            verify_url = "http://localhost:8080/api/attendance/verify"
            res = requests.post(verify_url, json={"userId": user_id})
            
            status = res.json().get('status')
            if status == "SUCCESS":
                color = (0, 255, 0) # Green for pass
                label = f"{user_name}: PRESENT"
            else:
                color = (0, 0, 255) # Red for network fail
                label = f"{user_name}: DEVICE NOT FOUND"

            # Draw the box and label
            for (top, right, bottom, left) in face_locations:
                cv2.rectangle(frame, (left*4, top*4), (right*4, bottom*4), color, 2)
                cv2.putText(frame, label, (left*4, bottom*4 + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    cv2.imshow('Smart Attendance Scanner', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()