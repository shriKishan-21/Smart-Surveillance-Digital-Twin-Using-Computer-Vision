# Testing embedding_extractor
# from recognition.embedding_extractor import EmbeddingExtractor

# extractor = EmbeddingExtractor()

# embedding = extractor.extract(
#     "Data/faces/Bharat/b_0.jpg"
# )

# print(embedding.shape)


# testing template_database
# from recognition.template_database import TemplateDatabase

# db = TemplateDatabase()

# print(db.get_all().keys())

# test search
# from recognition.embedding_extractor import EmbeddingExtractor
# from recognition.template_database import TemplateDatabase
# from recognition.embedding_search import EmbeddingSearch

# extractor = EmbeddingExtractor()

# database = TemplateDatabase()

# search = EmbeddingSearch(
#     database.get_all()
# )

# query = extractor.extract(
#     "Data/faces/Bharat/b_10.jpg"
# )

# name, score = search.find_best_match(
#     query
# )

# print(name)
# print(score)

# test recognition service
# from recognition.recognition_service import RecognitionService

# service = RecognitionService()

# result = service.recognize(
#     "Data/faces/Bharat/b_7.jpg"
# )

# print(result)

# testing state_manager
from twin.state_manager import StateManager

state = StateManager()

state.update(
    7,
    "Rahul",
    "ENTRY",
    (100,200)
)

state.update(
    7,
    "Rahul",
    "HALL",
    (150,220)
)

print(
    state.get_all()
)