from ultralytics import YOLO
import cv2
import time
import os

# Load YOLO model
model_path = os.path.join(os.path.dirname(__file__), "../../yolov8n.pt")
model = YOLO(model_path)

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam")
    exit()

# FPS variables
previous_time = time.time()


while True:

    ret, frame = cap.read()

    if not ret:
        break
    
    # To calculate inference time
    start_time = time.time()

    # Run YOLO detection
    results = model(frame)
    
    
    # To calculate inference time
    end_time = time.time()
    inference_time = (end_time - start_time) * 1000

    # Draw detections
    annotated_frame = results[0].plot()

    # FPS calculation
    current_time = time.time()
    fps = 1 / (current_time - previous_time)
    previous_time = current_time

    # Display FPS and Inference Time
    cv2.putText(
        annotated_frame,
        f"FPS: {int(fps)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )
    cv2.putText(
        annotated_frame,
        f"Inference: {int(inference_time)} ms",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    # Show output
    cv2.imshow("YOLO Human Detection", annotated_frame)

    # Quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()