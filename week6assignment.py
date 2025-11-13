def calculate_annualized_checkouts(book_tuple):
    book_id, genre, pub_year, total_checkouts = book_tuple
    if pub_year == 2024:
        return total_checkouts
    return total_checkouts / (2024 - pub_year)

def find_most_popular_book(library_data):
    max_rate = 0
    popular_books = []
    for book in library_data:
        rate = calculate_annualized_checkouts(book)
        if rate > max_rate:
            max_rate = rate
            popular_books = [book[0]]
        elif rate == max_rate:
            popular_books.append(book[0])
    return sorted(popular_books)[0]

def get_books_in_genre(library_data, genre_name):
    result = []
    for book in library_data:
        if book[1] == genre_name:
            result.append(book[0])
    return sorted(result)



def get_genre_circulation_summary(library_data):
    genre_totals = {}
    for book in library_data:
        genre = book[1]
        checkouts = book[3]
        if genre not in genre_totals:
            genre_totals[genre] = 0
        genre_totals[genre] += checkouts
    summary = []
    for genre in sorted(genre_totals.keys()):
        summary.append((genre, genre_totals[genre]))
    return summary



def analyze_library(library_data):
    most_popular = find_most_popular_book(library_data)
    fantasy_books = get_books_in_genre(library_data, 'Fantasy')
    genre_summary = get_genre_circulation_summary(library_data)
    return (most_popular, fantasy_books, genre_summary)



library_data = [
    ('B101', 'Fantasy', 2001, 506),
    ('B205', 'Sci-Fi', 1999, 600),
    ('B102', 'Fantasy', 2015, 207),
    ('B301', 'Mystery', 2020, 100),
    ('B206', 'Sci-Fi', 2018, 144)
]


print(analyze_library(library_data))
