import csv

def read_books(filename):
    """Reads all rows from the CSV file and returns them as a list."""
    with open(filename, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        header = next(reader)
        return list(reader)

def filter_by_genre(books, target_genre):
    """Returns a list of books matching the specified genre."""
    return [book for book in books if book[2].strip() == target_genre]

def save_books_to_file(filename, books):
    """Writes a list of book rows to the specified text file."""
    with open(filename, mode='w', encoding='utf-8') as file:
        for book in books:
            file.write(','.join(book) + '\n')

def main():
    genre_files = {
        'Fantasy': 'books_fantasy.txt',
        'Historical': 'books_historical.txt',
        'Romance': 'books_romance.txt',
        'Classic': 'books_classic.txt'
    }

    all_books = read_books('books.csv')

    for genre, output_file in genre_files.items():
        matching_books = filter_by_genre(all_books, genre)
        save_books_to_file(output_file, matching_books)
        print(f"Saved {len(matching_books)} {genre} books to {output_file}")

if __name__ == '__main__':
    main()