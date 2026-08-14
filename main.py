import sys
from stats import get_num_words
from stats import get_num_chars
from stats import sort_by_char_num
from stats import chars_dict_to_sorted_list


if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(book_path: str) -> str:
    with open(book_path, 'r') as book:
        return book.read()
    
def print_report(book_path: str, num_words: int, sorted_char_counts: list[tuple[str, int]]) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("-------- Character Count -------")
    for char, count in sorted_char_counts:
        if char.isalpha():
            print(f"{char}: {count}")
    print("============= END ===============")

def main() -> None:
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = get_num_words(book_text)
    char_counts = get_num_chars(book_text)
    sorted_char_counts = chars_dict_to_sorted_list(char_counts)
    print_report(book_path, num_words, sorted_char_counts)

main()