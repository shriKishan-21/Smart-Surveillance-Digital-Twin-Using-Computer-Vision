import cv2
from ultralytics import YOLO

from recognition.recognition_service import RecognitionService
from recognition.identity_cache import IdentityCache

from twin.state_manager import StateManager
from twin.zone_manager import ZoneManager
from twin.heatmap_engine import HeatmapEngine
from twin.occupancy_analyzer import OccupancyAnalyzer
from twin.movement_analyzer import MovementAnalyzer
from twin.trajectory_visualizer import TrajectoryVisualizer
from twin.event_logger import EventLogger


# ==========================
# INITIALIZATION
# ==========================

model = YOLO("yolov8n.pt")

recognition_service = RecognitionService()
identity_cache = IdentityCache()

state_manager = StateManager()
zone_manager = ZoneManager()

occupancy_analyzer = OccupancyAnalyzer()
movement_analyzer = MovementAnalyzer()
trajectory_visualizer = TrajectoryVisualizer()

event_logger = EventLogger()

cap = cv2.VideoCapture(0)

ret, frame = cap.read()

if not ret:
    raise Exception("Unable to open webcam")

height, width, _ = frame.shape

heatmap_engine = HeatmapEngine(
    width,
    height
)

show_heatmap = False

# ==========================
# MAIN LOOP
# ==========================

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = model.track(
        frame,
        persist=True,
        classes=[0]
    )

    annotated_frame = results[0].plot()

    boxes = results[0].boxes

    if boxes is not None:

        for box in boxes:

            if box.id is None:
                continue

            track_id = int(box.id[0])

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            centroid = (cx, cy)

            # =====================
            # ZONE ANALYSIS
            # =====================

            zone = zone_manager.get_zone(
                cx,
                width
            )

            # =====================
            # RECOGNITION
            # =====================

            if identity_cache.exists(
                track_id
            ):

                identity = identity_cache.get(
                    track_id
                )

            else:

                identity = "Unknown"

                try:

                    face_crop = frame[
                        y1:y2,
                        x1:x2
                    ]

                    result = (
                        recognition_service
                        .recognize(
                            face_crop
                        )
                    )

                    if result["matched"]:

                        identity = result[
                            "identity"
                        ]

                        identity_cache.set(
                            track_id,
                            identity
                        )

                        event_logger.log(
                            {
                                "track_id":
                                track_id,

                                "identity":
                                identity,

                                "event":
                                "RECOGNIZED"
                            }
                        )

                except Exception:
                    pass

            # =====================
            # UPDATE STATE
            # =====================

            state_manager.update(
                track_id,
                identity,
                zone,
                centroid
            )

            entity = (
                state_manager
                .get_entity(
                    track_id
                )
            )

            # =====================
            # MOVEMENT ANALYSIS
            # =====================

            direction = (
                movement_analyzer
                .get_direction(
                    entity[
                        "trajectory"
                    ]
                )
            )

            # =====================
            # HEATMAP
            # =====================

            heatmap_engine.update(
                cx,
                cy
            )

            # =====================
            # TRAJECTORY
            # =====================

            trajectory_visualizer.draw(
                annotated_frame,
                entity[
                    "trajectory"
                ]
            )

            # =====================
            # DISPLAY INFO
            # =====================

            cv2.putText(
                annotated_frame,
                f"{identity}",
                (x1, y1 - 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

            cv2.putText(
                annotated_frame,
                f"ID:{track_id}",
                (x1, y1 - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 0, 0),
                2
            )

            cv2.putText(
                annotated_frame,
                zone,
                (x1, y2 + 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 255),
                2
            )

            cv2.putText(
                annotated_frame,
                direction,
                (x1, y2 + 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 0),
                2
            )

    # ==========================
    # OCCUPANCY
    # ==========================

    occupancy = (
        occupancy_analyzer
        .get_occupancy(
            state_manager.get_all()
        )
    )

    cv2.putText(
        annotated_frame,
        f"Occupancy: {occupancy}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    # ==========================
    # ZONE LINES
    # ==========================

    cv2.line(
        annotated_frame,
        (width // 3, 0),
        (width // 3, height),
        (255, 255, 0),
        2
    )

    cv2.line(
        annotated_frame,
        (2 * width // 3, 0),
        (2 * width // 3, height),
        (255, 255, 0),
        2
    )

    # ==========================
    # HEATMAP TOGGLE
    # ==========================

    if show_heatmap:

        display_frame = (
            heatmap_engine.overlay(
                annotated_frame,
                alpha=0.6
            )
        )

    else:

        display_frame = (
            annotated_frame
        )

    cv2.imshow(
        "Digital Twin Surveillance",
        display_frame
    )

    key = (
        cv2.waitKey(1)
        & 0xFF
    )

    if key == ord("h"):
        show_heatmap = (
            not show_heatmap
        )

    elif key == ord("q"):
        break

# ==========================
# CLEANUP
# ==========================

cap.release()
cv2.destroyAllWindows()