def get_word_count(book_string):
    word_count = 0
    word_list = book_string.split()

    for word in word_list:
        word_count += 1

    return word_count

def char_count(book_string):
    char_dict = {}
    for char in book_string.lower():
        if char.isalpha():
            if char in char_dict:
                char_dict[char] += 1
            else:
                char_dict[char] = 1
    return char_dict

def sort_on(items):
    return items["num"]

def chars_dict_to_sorted_list(char_count):
    dict_list = []

    for char, num in char_count.items():
        dict_list.append({"char":char, "num":num})
    
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list