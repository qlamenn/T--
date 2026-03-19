from library import Library


def print_menu():
    print("\n" + "=" * 50)
    print("T-Библиотека - Система управления личной библиотекой")
    print("=" * 50)
    print("1. Добавить книгу")
    print("2. Просмотреть все книги")
    print("3. Сортировать книги")
    print("4. Фильтровать книги")
    print("5. Добавить/убрать из избранного")
    print("6. Изменить статус прочтения")
    print("7. Просмотреть избранное")
    print("8. Удалить книгу")
    print("9. Поиск книг")
    print("0. Выход")
    print("=" * 50)


def main():
    library = Library()

    while True:
        print_menu()
        choice = input("Выберите действие: ")

        if choice == '1':
            library.add_book()
        elif choice == '2':
            library.view_books()
        elif choice == '3':
            library.sort_books()
        elif choice == '4':
            library.filter_books()
        elif choice == '5':
            library.toggle_favorite()
        elif choice == '6':
            library.toggle_read_status()
        elif choice == '7':
            library.view_favorites()
        elif choice == '8':
            library.delete_book()
        elif choice == '9':
            library.search_books()
        elif choice == '0':
            print("\nСпасибо за использование T-Библиотеки!")
            break
        else:
            print("Неверный выбор. Пожалуйста, попробуйте снова.")


if __name__ == "__main__":
    main()