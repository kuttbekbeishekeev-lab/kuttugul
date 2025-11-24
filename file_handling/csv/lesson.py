# import csv
# with open('bay.csv','w', encoding='utf-8') as h:
#     hey = csv.writer(h)
#
# person = [
#     ['name', 'age'],
#     ['kutuy', 16],
#     ['izat', 16],
#     ['argen', 16],
#     ['elhan', 45],
#     ['almanbet',33],
#     ['baytur',26]
# ]
# with open('person.csv','w', encoding='utf-8') as g:
#     t = csv.writer(g)
#     t.writerows(person)
#
# with open('lesson.csv' 'r', encoding='utf-8') as pri:
#     r = csv.reader(pri)
#     next(r)
#     for i in r:
#         if i >= 25
import json
from xml.etree.ElementTree import indent


def save_books(books):
    with open('books.json','w', encoding='utf-8') as w:
        json.dump(books,w, ensure_ascii=False,indent=4)

def add_books(books):
    title = input('Введите название книги:')
    author = input('Введите автора:')
    year = input('Введите год выпуска:')
    books.append({'title': title, 'author': author, 'year': year})
    save_books(books)
    print('Книга дб:')

def remove_book(books):
    title = input('введи книгу для уд:')
    for book in books:
        if book['title'].lower() == title.lower():
            books.remove(book)
            save_books(books)
            print('кн удален')
            return
        print('кн не найден')

def search_books(books):
    keyword = input('вед название книг дл поиска:').lower()
    found = [book for book in books if keyword in book['title'].lower()]
    if found:
        for book in found:
            print(f'{book['title']} - {book["author"]} ({book["year"]})')
    else:
        print('кн не найден.')

def sort_books(books):
    key = input('сортироват по(title/author/year):').lower()
    for book in books:
        if book



















# with open('person.csv', 'r', encoding='utf-8', newline='') as f:
#     print(f.read())

