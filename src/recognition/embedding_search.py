import numpy as np


class EmbeddingSearch:

    def __init__(self, database):

        self.database = database

    def cosine_similarity(
        self,
        a,
        b
    ):

        return np.dot(a, b) / (
            np.linalg.norm(a)
            * np.linalg.norm(b)
        )

    def find_best_match(
        self,
        query_embedding
    ):

        best_name = None
        best_score = -1

        for (
            person,
            embedding
        ) in self.database.items():

            score = self.cosine_similarity(
                query_embedding,
                embedding
            )

            if score > best_score:

                best_score = score
                best_name = person

        return (
            best_name,
            best_score
        )