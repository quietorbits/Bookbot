import sys
from stats import get_word_count, char_count, chars_dict_to_sorted_list

if len(sys.argv) != 2:
    print("Bookbot here to count word and chew Gum and i'm all out of Gum"
        "\n Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def main():
    
    book = get_book_text(sys.argv[1])
    total_words = get_word_count(book)
    character_count = char_count(book)
    sorted_character_count = chars_dict_to_sorted_list(character_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")   
    print(f"Found {total_words} total words")
    print("--------- Character Count -------")

    for item in sorted_character_count:

        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

        



def get_book_text(book_path):

    with open(book_path) as book:

        book_string = book.read()
    return book_string


if __name__ == "__main__":
    main()

