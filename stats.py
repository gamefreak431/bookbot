def get_num_words(book_text):
    return len(book_text.split())

def get_num_chars(book_text):
    lower_text = book_text.lower()
    unique_chars = set(lower_text)
    output = {}
    for char in unique_chars:
        output[char] = lower_text.count(char)
    return output

def sort_by_char_num(char_counts):
    output = []
    for char, count in char_counts.items():
        output.append({"char": char, "num": count})
    def sort(item):
        return item["num"]
    output.sort(reverse=True, key=sort)
    return output