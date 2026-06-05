import pickle
from pathlib import Path


class TemplateDatabase:

    def __init__(self):

        self.templates = {}

        self.load()

    def load(self):

        folder = Path(
            "Database/embeddings"
        )

        for file in folder.glob("*.pkl"):

            with open(file, "rb") as f:

                self.templates[
                    file.stem
                ] = pickle.load(f)

    def get_all(self):

        return self.templates