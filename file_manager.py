import json
import os
from book import Book


class FileManager:
    DATA_DIR = "data"
    DATA_FILE = os.path.join(DATA_DIR, "library.json")

    @classmethod
    def ensure_data_dir(cls):
        if not os.path.exists(cls.DATA_DIR):
            os.makedirs(cls.DATA_DIR)

    @classmethod
    def save_books(cls, books):
        cls.ensure_data_dir()
        data = [book.to_dict() for book in books]
        with open(cls.DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    @classmethod
    def load_books(cls):
        if not os.path.exists(cls.DATA_FILE):
            return []

        if os.path.getsize(cls.DATA_FILE) == 0:
            return []

        try:
            with open(cls.DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)

            return [Book.from_dict(book_data) for book_data in data]
        except json.JSONDecodeError:
            return []