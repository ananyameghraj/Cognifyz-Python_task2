import string

def count_words_in_file(filename: str):
    word_counts = {}
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                # Remove punctuation and convert to lowercase
                line = line.translate(str.maketrans('', '', string.punctuation)).lower()
                words = line.split()
                for word in words:
                    word_counts[word] = word_counts.get(word, 0) + 1
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
        return
    
    # Print results in alphabetical order
    for word in sorted(word_counts):
        print(f"{word}: {word_counts[word]}")

if __name__ == "__main__":
    filename = input("Enter the name of the text file: ")
    count_words_in_file(filename)