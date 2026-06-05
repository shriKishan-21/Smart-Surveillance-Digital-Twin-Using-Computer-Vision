import cv2


class TrajectoryVisualizer:

    def draw(
        self,
        frame,
        trajectory
    ):

        if len(trajectory) < 2:
            return frame

        for i in range(
            1,
            len(trajectory)
        ):

            cv2.line(
                frame,
                trajectory[i-1],
                trajectory[i],
                (0,255,255),
                2
            )

        return frame