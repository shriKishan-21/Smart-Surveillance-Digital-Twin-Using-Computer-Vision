import cv2
import numpy as np


class HeatmapEngine:

    def __init__(self, width, height):

        self.width = width
        self.height = height

        self.heatmap = np.zeros(
            (height, width),
            dtype=np.float32
        )

    def update(self, x, y):

        # Fade old activity
        self.heatmap *= 0.999

        radius = 20

        cv2.circle(
            self.heatmap,
            (int(x), int(y)),
            radius,
            1,
            -1
        )

    def render(self):

        normalized = cv2.normalize(
            self.heatmap,
            None,
            0,
            255,
            cv2.NORM_MINMAX
        )

        normalized = normalized.astype(
            np.uint8
        )

        colored = cv2.applyColorMap(
            normalized,
            cv2.COLORMAP_JET
        )

        return colored

    def overlay(self, frame, alpha=0.5):

        heatmap_img = self.render()

        overlay = cv2.addWeighted(
            frame,
            1 - alpha,
            heatmap_img,
            alpha,
            0
        )

        return overlay