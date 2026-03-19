from book import Book
from file_manager import FileManager


class Library:
    def __init__(self):
        self.books = FileManager.load_books()

    def save_data(self):
        FileManager.save_books(self.books)

    def add_book(self):
        print("\n--- Добавление новой книги ---")
        title = input("Название: ")
        author = input("Автор: ")
        genre = input("Жанр: ")

        while True:
            try:
                year = int(input("Год издания: "))
                break
            except ValueError:
                print("Ошибка: введите корректный год")

        description = input("Краткое описание: ")

        book = Book(title, author, genre, year, description)
        self.books.append(book)
        self.save_data()
        print("Книга успешно добавлена!")

    def view_books(self, filtered_books=None):
        books_to_show = filtered_books if filtered_books is not None else self.books

        if not books_to_show:
            print("\nВ библиотеке нет книг")
            return

        print(f"\n--- Список книг ({len(books_to_show)}) ---")
        for i, book in enumerate(books_to_show, 1):
            print(f"{i}. {book}")
            print()

    def sort_books(self):
        if not self.books:
            print("\nВ библиотеке нет книг")
            return

        print("\n--- Сортировка книг ---")
        print("1. По названию")
        print("2. По автору")
        print("3. По году издания")

        choice = input("Выберите способ сортировки: ")

        if choice == '1':
            sorted_books = sorted(self.books, key=lambda x: x.title.lower())
            self.view_books(sorted_books)
        elif choice == '2':
            sorted_books = sorted(self.books, key=lambda x: x.author.lower())
            self.view_books(sorted_books)
        elif choice == '3':
            sorted_books = sorted(self.books, key=lambda x: x.year)
            self.view_books(sorted_books)
        else:
            print("Неверный выбор")

    def filter_books(self):
        if not self.books:
            print("\nВ библиотеке нет книг")
            return

        print("\n--- Фильтрация книг ---")
        print("1. По жанру")
        print("2. По статусу прочтения")

        choice = input("Выберите тип фильтрации: ")

        if choice == '1':
            genre = input("Введите жанр: ")
            filtered = [b for b in self.books if b.genre.lower() == genre.lower()]
            self.view_books(filtered)
        elif choice == '2':
            print("1. Прочитанные")
            print("2. Не прочитанные")
            status_choice = input("Выберите статус: ")

            if status_choice == '1':
                filtered = [b for b in self.books if b.is_read]
            elif status_choice == '2':
                filtered = [b for b in self.books if not b.is_read]
            else:
                print("Неверный выбор")
                return

            self.view_books(filtered)
        else:
            print("Неверный выбор")

    def toggle_favorite(self):
        self._modify_book_status("добавления/удаления из избранного",
                                 lambda book: setattr(book, 'is_favorite', not book.is_favorite))

    def toggle_read_status(self):
        self._modify_book_status("изменения статуса прочтения",
                                 lambda book: setattr(book, 'is_read', not book.is_read))

    def _modify_book_status(self, action_name, modify_func):
        if not self.books:
            print("\nВ библиотеке нет книг")
            return

        self.view_books()
        try:
            index = int(input(f"Введите номер книги для {action_name}: ")) - 1
            if 0 <= index < len(self.books):
                modify_func(self.books[index])
                self.save_data()
                print("Статус успешно изменен!")
            else:
                print("Неверный номер книги")
        except ValueError:
            print("Ошибка: введите число")

    def view_favorites(self):
        favorites = [b for b in self.books if b.is_favorite]
        if favorites:
            self.view_books(favorites)
        else:
            print("\nВ избранном нет книг")

    def delete_book(self):
        if not self.books:
            print("\nВ библиотеке нет книг")
            return

        self.view_books()
        try:
            index = int(input("Введите номер книги для удаления: ")) - 1
            if 0 <= index < len(self.books):
                deleted_book = self.books.pop(index)
                self.save_data()
                print(f"Книга '{deleted_book.title}' удалена")
            else:
                print("Неверный номер книги")
        except ValueError:
            print("Ошибка: введите число")

    def search_books(self):
        if not self.books:
            print("\nВ библиотеке нет книг")
            return

        keyword = input("Введите ключевое слово для поиска: ").lower()

        results = []
        for book in self.books:
            if (keyword in book.title.lower() or
                    keyword in book.author.lower() or
                    keyword in book.description.lower()):
                results.append(book)

        if results:
            print(f"\nНайдено книг: {len(results)}")
            self.view_books(results)
        else:
            print("Книги не найдены")