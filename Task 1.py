book_profile = {
    "title": "Основи програмування",
    "author": "Іван Петренко",
    "year": 2023,
    "publisher_info": {
        "name": "Наукова думка",
        "city": "Київ",
        'book series': 'навчальна література'
    }
}

print(f'Назва книги: {book_profile['title']}\nАвтор книги: {book_profile['author']}')

print(f'Видавництво: {book_profile["publisher_info"]["name"]}')

print(f'Книга "{book_profile['title']}" автора {book_profile['author']} була видана у місті {book_profile['publisher_info']['city']}. Книжкова серія: {book_profile['publisher_info']['book series']}.')

print(book_profile.get('year', 'Рік видання невідомий'))