def get_book_words(b):
    word_list = b.split()
    return len(word_list)

def get_book_characters(s):
    num_chars = {}
    for c in s:
        c = c.lower()
        if c in num_chars:
            num_chars[c] += 1
        else:
            num_chars[c] = 1
    return num_chars

def sort_on(items):
    return items["num"]

def chars_dict_to_sorted_list(num_chars_dict):
    sorted_list = []
    for ch in num_chars_dict:
        sorted_list.append({"char": ch, "num": num_chars_dict[ch]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list