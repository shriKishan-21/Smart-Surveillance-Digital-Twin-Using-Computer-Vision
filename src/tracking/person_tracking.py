from ultralytics import YOLO
import cv2
import math

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

# Tracking data
object_id = 0
center_points = {}

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Run YOLO
    results = model(frame)

    detections = results[0].boxes

    current_objects = {}

    for box in detections:

        cls = int(box.cls[0])

        # Person class in COCO = 0
        if cls == 0:

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Calculate centroid
            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)

            same_object_detected = False

            for id, pt in center_points.items():

                distance = math.hypot(cx - pt[0], cy - pt[1])

                # Distance threshold
                if distance < 50:
                    current_objects[id] = (cx, cy)
                    same_object_detected = True
                    break

            # New object
            if not same_object_detected:
                current_objects[object_id] = (cx, cy)
                object_id += 1

            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

            # Draw centroid
            cv2.circle(frame, (cx, cy), 5, (0,0,255), -1)

    # Update tracking dictionary
    center_points = current_objects.copy()

    # Draw IDs
    for id, pt in center_points.items():
        cv2.putText(
            frame,
            f"ID {id}",
            (pt[0], pt[1] - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255,0,0),
            2
        )

    cv2.imshow("Person Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()