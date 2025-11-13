def count_words(book):
    count = 0
    words = book.split()
    for word in words:
        count += 1
    return count

def count_chars(book_text):
    chars_dict = {}
    book_text = (book_text.lower()).split()
    for word in book_text :
        for letter in word :
            if letter not in chars_dict :
                chars_dict[letter] = 0
                pass
            chars_dict[letter] += 1
    return chars_dict

#Helper function
def sort_on(items):
    return items["count"]

def sort_dict(chars_dict, count):
    dict_list = []
    for key in chars_dict :
        dict_list.append({"char": key, "count": chars_dict[key]})
    dict_list.sort(reverse = True, key = sort_on)
    return dict_list
