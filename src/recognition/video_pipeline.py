import cv2
import time

# Open Webcame
cap = cv2.VideoCapture(0)

# Check Webcame access
if not cap.isOpened():
    print("Error: Cannot access webcam")
    exit()
    
previous_time = 0
    
while True:
    # Read frame
    ret,frame = cap.read()
    
    if not ret:
        print("Failed to capture frame")
        break
    
    # FPS calculation
    current_time = time.time()
    
    fps = 1/ (current_time-previous_time)
    previous_time = current_time
    
    # Get frame dimensions
    height,width,channel = frame.shape
    
    # Show FPS
    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20,40),
        cv2.FONT_HERSHEY_SCRIPT_SIMPLEX,
        1,
        (0,255,0),
        2
    )
    
    # Show Resolution
    cv2.putText(
        frame,
        f"Resolution: {width}x{height}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 0),
        2
    )
    
    # Display Frame
    cv2.imshow("Digital Twin Video Pipeline", frame)
    
    # Exit when q is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
# Release resources
cap.release()
cv2.destroyAllWindows()

# Press q to quit