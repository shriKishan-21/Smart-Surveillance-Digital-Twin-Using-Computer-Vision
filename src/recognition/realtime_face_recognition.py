# from deepface import DeepFace
# import cv2

# # Open webcam
# cap = cv2.VideoCapture(0)

# while True:

#     ret, frame = cap.read()

#     if not ret:
#         break

#     try:

#         # Face recognition
#         result = DeepFace.find(
#             img_path=frame,
#             db_path="Data/faces",
#             enforce_detection=False
#         )

#         # If match found
#         if len(result) > 0 and len(result[0]) > 0:

#             identity = result[0]['identity'][0]

#             cv2.putText(
#                 frame,
#                 f"MATCH FOUND",
#                 (20, 40),
#                 cv2.FONT_HERSHEY_SIMPLEX,
#                 1,
#                 (0,255,0),
#                 2
#             )

#             cv2.putText(
#                 frame,
#                 identity,
#                 (20, 80),
#                 cv2.FONT_HERSHEY_SIMPLEX,
#                 0.7,
#                 (255,0,0),
#                 2
#             )

#     except Exception as e:
#         print(e)

#     cv2.imshow("Real-Time Face Recognition", frame)

#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

from deepface import DeepFace
import cv2

cap = cv2.VideoCapture(0)

frame_count = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_count += 1

    # Run recognition every 30 frames
    if frame_count % 30 == 0:

        try:

            result = DeepFace.find(
                img_path=frame,
                db_path="Data/faces",
                enforce_detection=False
            )

            if len(result) > 0 and len(result[0]) > 0:

                identity = result[0]['identity'][0]

                cv2.putText(
                    frame,
                    "MATCH FOUND",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,0),
                    2
                )

                cv2.putText(
                    frame,
                    identity,
                    (20,80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255,0,0),
                    2
                )

        except Exception as e:
            print(e)

    cv2.imshow("Optimized Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()