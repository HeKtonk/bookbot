import sys
from stats import count_words
from stats import count_chars
from stats import sort_dict

def get_book_text(filepath):
    with open(filepath) as f:
        file_content = f.read()
        return file_content

def main():
    
    if len(sys.argv) < 2 :
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_text = get_book_text(sys.argv[1])
    
    count = count_words(book_text)
    
    chars_dict = count_chars(book_text)
   
    dict_sorted = sort_dict(chars_dict, count)
    
    print(f"""============ BOOKBOT ============\n
Analyzing book found at {sys.argv}...\n
----------- Word Count ----------\n
Found {count} total words\n
--------- Character Count -------""")
    
    for dict in dict_sorted :
        if not dict["char"].isalpha():
            continue
        print(f"{dict['char']}: {dict['count']}")
    
    print("============= END ===============")

main()
