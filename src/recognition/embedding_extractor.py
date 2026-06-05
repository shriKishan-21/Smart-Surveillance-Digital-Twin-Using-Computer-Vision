from deepface import DeepFace
import numpy as np


class EmbeddingExtractor:

    def __init__(self):
        self.model_name = "Facenet512"

    def extract(self, image):

        result = DeepFace.represent(
            img_path=image,
            model_name=self.model_name,
            enforce_detection=True
        )

        embedding = result[0]["embedding"]

        return np.array(embedding)