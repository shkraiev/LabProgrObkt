# Główny program z menu tekstowym.
# Tutaj użytkownik wybiera opcje i program korzysta z klasy Library.

from library import Library

def show_menu():
    # Proste menu wyboru
    print("")
    print("=== BIBLIOTEKA (prosta wersja) ===")
    print("1) Wyświetl wszystkie książki")
    print("2) Dodaj książkę")
    print("3) Wypożycz książkę")
    print("4) Zwróć książkę")
    print("5) Szukaj (tytuł/autor)")
    print("6) Zapisz do JSON")
    print("7) Wyjdź")
    print("===============================")

def print_books(lib):
    # Wyświetlenie listy książek w bibliotece
    books = lib.list_books()
    if len(books) == 0:
        print("Brak książek w bibliotece.")
        return
    print("")
    print("# | Tytuł — Autor (Rok) [Status]")
    print("--+----------------------------------------------")
    i = 0
    while i < len(books):
        b = books[i]
        if b.is_available == True:
            status = "dostępna"
        else:
            status = "wypożyczona"
        print(str(i) + " | " + b.title + " — " + b.author + " (" + str(b.year) + ") [" + status + "]")
        i = i + 1

def add_book_flow(lib):
    # Dodawanie książki przez użytkownika
    title = input("Podaj tytuł: ")
    author = input("Podaj autora: ")
    year = input("Podaj rok wydania: ")
    if title.strip() == "" or author.strip() == "":
        print("Błąd: tytuł i autor nie mogą być puste.")
        return
    b = lib.add_book(title, author, year)
    print("Dodano: „" + b.title + "” — " + b.author + " (" + str(b.year) + ").")

def borrow_flow(lib):
    # Wypożyczenie książki
    print_books(lib)
    if len(lib.list_books()) == 0:
        return
    idx = input("Podaj indeks książki do wypożyczenia: ")
    try:
        idx = int(idx)
    except:
        print("Błąd: indeks musi być liczbą.")
        return
    msg = lib.borrow_book(idx)
    print(msg)

def return_flow(lib):
    # Zwrot książki
    print_books(lib)
    if len(lib.list_books()) == 0:
        return
    idx = input("Podaj indeks książki do zwrotu: ")
    try:
        idx = int(idx)
    except:
        print("Błąd: indeks musi być liczbą.")
        return
    msg = lib.return_book(idx)
    print(msg)

def search_flow(lib):
    # Wyszukiwanie książki po tytule lub autorze
    q = input("Wpisz frazę do wyszukiwania: ")
    if q.strip() == "":
        print("Pusta fraza.")
        return
    res = lib.search(q)
    if len(res) == 0:
        print("Brak wyników.")
    else:
        print("Znalezione pozycje (indeksy):", res)
        print_books(lib)

def main():
    # Główna funkcja programu
    lib = Library()
    # Wczytanie danych z pliku, jeśli istnieje
    lib.load_from_file("library.json")

    # Jeśli biblioteka pusta – dodaj kilka przykładowych książek
    if len(lib.list_books()) == 0:
        lib.add_book("Lalka", "Bolesław Prus", 1890)
        lib.add_book("Pan Tadeusz", "Adam Mickiewicz", 1834)
        lib.add_book("Solaris", "Stanisław Lem", 1961)
        lib.save_to_file("library.json")

    # Pętla programu – użytkownik wybiera opcje
    while True:
        show_menu()
        choice = input("Wybierz opcję (1-7): ")

        if choice == "1":
            print_books(lib)
        elif choice == "2":
            add_book_flow(lib)
        elif choice == "3":
            borrow_flow(lib)
        elif choice == "4":
            return_flow(lib)
        elif choice == "5":
            search_flow(lib)
        elif choice == "6":
            lib.save_to_file("library.json")
            print("Zapisano do pliku library.json.")
        elif choice == "7":
            # Przy wyjściu zapisuję stan biblioteki
            lib.save_to_file("library.json")
            print("Koniec. Zapisano stan biblioteki.")
            break
        else:
            print("Nieznana opcja.")

if __name__ == "__main__":
    main()
