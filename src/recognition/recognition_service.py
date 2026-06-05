# we encapsulate all recognition logic into a single service

from recognition.embedding_extractor import EmbeddingExtractor
from recognition.template_database import TemplateDatabase
from recognition.embedding_search import EmbeddingSearch


class RecognitionService:

    def __init__(self):

        self.extractor = EmbeddingExtractor()

        self.database = TemplateDatabase()

        self.search = EmbeddingSearch(
            self.database.get_all()
        )

        self.threshold = 0.75

    def recognize(self, image):

        try:

            embedding = self.extractor.extract(
                image
            )

            identity, score = (
                self.search.find_best_match(
                    embedding
                )
            )

            if score >= self.threshold:

                return {
                    "identity": identity,
                    "score": float(score),
                    "matched": True
                }

            return {
                "identity": "Unknown",
                "score": float(score),
                "matched": False
            }

        except Exception as e:

            return {
                "identity": "Unknown",
                "score": 0,
                "matched": False,
                "error": str(e)
            }