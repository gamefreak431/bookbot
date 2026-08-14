import sys
from stats import get_num_words
from stats import get_num_chars
from stats import sort_by_char_num

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(book_path: str) -> str:
    with open(book_path, 'r') as book:
        return book.read()

def main() -> None:
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = get_num_words(book_text)
    char_counts = get_num_chars(book_text)
    sorted_char_counts = sort_by_char_num(char_counts)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("-------- Character Count -------")
    for item in sorted_char_counts:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

main()