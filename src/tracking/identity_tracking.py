from ultralytics import YOLO
from deepface import DeepFace
import cv2
from datetime import datetime

# Load YOLO model
model = YOLO("yolov8n.pt")

# Webcam
cap = cv2.VideoCapture(0)

# Identity memory
known_identities = {}

frame_count = 0

# Event logs
event_logs = []

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_count += 1

    # Tracking
    results = model.track(
        frame,
        persist=True,
        classes=[0]
    )

    annotated_frame = results[0].plot()

    boxes = results[0].boxes

    if boxes is not None:

        for box in boxes:

            # Get tracking ID
            if box.id is not None:

                track_id = int(box.id[0])

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # If identity already known
                if track_id in known_identities:

                    identity = known_identities[track_id]

                else:

                    identity = "Unknown"

                    # Run recognition every 30 frames
                    if frame_count % 30 == 0:

                        face_crop = frame[y1:y2, x1:x2]

                        try:

                            result = DeepFace.find(
                                img_path=face_crop,
                                db_path="Data/faces",
                                enforce_detection=False,
                                silent=True
                            )

                            if len(result) > 0 and len(result[0]) > 0:

                                identity_path = result[0]['identity'][0]

                                identity = identity_path.split("\\")[-2]

                                # Save identity
                                known_identities[track_id] = identity
                                
                                event = {
                                    "track_id": track_id,
                                    "identity": identity,
                                    "time" : datetime.now().strftime("%H:%M:%S")
                                }
                                
                                event_logs.append(event)
                                
                                print(f"Event: {event}")

                        except:
                            pass
                        
                active_people = len(known_identities)

                # Draw identity
                cv2.putText(
                    annotated_frame,
                    f"ID {track_id}: {identity}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0,255,0),
                    2
                )
                
                cv2.putText(
                annotated_frame,
                f"Occupancy: {active_people}",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,255),
                2
                )

    cv2.imshow("Identity Tracking System", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()