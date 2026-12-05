import json
import os


MEMORY_FILE = "document_memory.json"


def load_documents():

    if os.path.exists(MEMORY_FILE):

        with open(MEMORY_FILE, "r", encoding="utf-8") as file:

            return json.load(file)

    return []


def save_documents(documents):

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:

        json.dump(
            documents,
            file,
            indent=4
        )