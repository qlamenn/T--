class Book:
    def __init__(self, title, author, genre, year, description):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.description = description
        self.is_read = False
        self.is_favorite = False

    def to_dict(self):
        return {
            'title': self.title,
            'author': self.author,
            'genre': self.genre,
            'year': self.year,
            'description': self.description,
            'is_read': self.is_read,
            'is_favorite': self.is_favorite
        }

    @staticmethod
    def from_dict(data):
        book = Book(
            data['title'],
            data['author'],
            data['genre'],
            data['year'],
            data['description']
        )
        book.is_read = data['is_read']
        book.is_favorite = data['is_favorite']
        return book

    def __str__(self):
        status = "✓ Прочитана" if self.is_read else "✗ Не прочитана"
        favorite = "★ В избранном" if self.is_favorite else "☆ Не в избранном"
        return f"{self.title} | {self.author} | {self.genre} | {self.year}\n   {status} | {favorite}\n   {self.description}"