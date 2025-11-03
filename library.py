# Prosty plik z klasami Book i Library.
# Zawiera tylko podstawowe funkcje i operacje na liście książek.

import json
import os

class Book:
    # Klasa pojedynczej książki
    def __init__(self, title, author, year):
        # Zapisuję dane o książce
        self.title = title
        self.author = author
        # Rok próbuję zamienić na liczbę
        try:
            self.year = int(year)
        except:
            self.year = year
        # Książka domyślnie dostępna
        self.is_available = True

    def borrow_book(self):
        # Wypożyczenie książki (zmiana dostępności)
        if self.is_available == True:
            self.is_available = False
            return "„" + str(self.title) + "” wypożyczona."
        else:
            return "„" + str(self.title) + "” jest już wypożyczona."

    def return_book(self):
        # Zwracanie książki (ustawienie na dostępna)
        self.is_available = True
        return "„" + str(self.title) + "” zwrócona."

    def to_dict(self):
        # Tworzę słownik z danych książki (do zapisu w pliku)
        return {
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "is_available": self.is_available
        }

    @staticmethod
    def from_dict(data):
        # Tworzy książkę z danych ze słownika (np. z pliku JSON)
        b = Book(data.get("title", ""), data.get("author", ""), data.get("year", 0))
        b.is_available = data.get("is_available", True)
        return b


class Library:
    # Klasa reprezentująca bibliotekę
    def __init__(self):
        # Lista wszystkich książek
        self.books = []

    def add_book(self, title, author, year):
        # Dodanie nowej książki do listy
        new_book = Book(title, author, year)
        self.books.append(new_book)
        return new_book

    def list_books(self):
        # Zwraca listę książek
        return self.books

    def borrow_book(self, index):
        # Wypożycza książkę o danym numerze
        if index < 0 or index >= len(self.books):
            return "Błąd: zły indeks."
        return self.books[index].borrow_book()

    def return_book(self, index):
        # Zwraca książkę o danym numerze
        if index < 0 or index >= len(self.books):
            return "Błąd: zły indeks."
        return self.books[index].return_book()

    def search(self, query):
        # Wyszukiwanie książki po tytule lub autorze
        q = str(query).lower()
        results = []
        i = 0
        while i < len(self.books):
            b = self.books[i]
            if q in b.title.lower() or q in b.author.lower():
                results.append(i)
            i = i + 1
        return results

    def save_to_file(self, path="library.json"):
        # Zapis listy książek do pliku JSON
        data = []
        for b in self.books:
            data.append(b.to_dict())
        f = open(path, "w", encoding="utf-8")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.close()

    def load_from_file(self, path="library.json"):
        # Wczytanie książek z pliku JSON, jeśli istnieje
        if os.path.exists(path) == False:
            return
        try:
            f = open(path, "r", encoding="utf-8")
            raw = json.load(f)
            f.close()
            self.books = []
            for item in raw:
                self.books.append(Book.from_dict(item))
        except:
            # Jeśli coś pójdzie nie tak – po prostu pusta lista
            self.books = []
