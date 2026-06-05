from deepface import DeepFace
from pathlib import Path
import numpy as np
import pickle

FACE_DIR = Path("Data/faces")
OUTPUT_DIR = Path("Database/embeddings")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

for person_folder in FACE_DIR.iterdir():

    if not person_folder.is_dir():
        continue

    person_name = person_folder.name

    embeddings = []

    print(f"Processing {person_name}")

    for image_path in person_folder.glob("*"):

        try:

            result = DeepFace.represent(
                img_path=str(image_path),
                model_name="Facenet512",
                enforce_detection=True
            )

            embedding = result[0]["embedding"]

            embeddings.append(embedding)

        except Exception as e:

            print(
                f"Failed {image_path.name}: {e}"
            )

    if len(embeddings) == 0:
        continue

    mean_embedding = np.mean(
        embeddings,
        axis=0
    )

    save_path = OUTPUT_DIR / f"{person_name}.pkl"

    with open(save_path, "wb") as f:
        pickle.dump(mean_embedding, f)

    print(
        f"Saved template for {person_name}"
    )