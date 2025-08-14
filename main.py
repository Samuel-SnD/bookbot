from stats import get_book_words, get_book_characters, chars_dict_to_sorted_list
import sys

def get_book_text(f):
    return f.read()

def main():

    if (len(sys.argv) != 2):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book = sys.argv[1]
    with open(f"{book}") as f:
        file_contents = get_book_text(f)
        num_words = get_book_words(file_contents)
        num_chars = get_book_characters(file_contents)
        chars = chars_dict_to_sorted_list(num_chars)
        
        print("============ BOOKBOT ============")
        print("Analyzing book found at books/frankenstein.txt...")
        print("----------- Word Count ----------")
        print(f"Found {num_words} total words")
        print("--------- Character Count -------")

        for item in chars:
            if item["char"].isalpha():
                print(f"{item['char']}: {item['num']}")

main()