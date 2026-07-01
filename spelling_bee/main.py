with open("common_words.txt", "r") as f:
    words: list[str] = f.read().splitlines()

letters: str = "UALGYB"
required_letter: str = "R"

letter_set: set[str] = set(letters + required_letter)
valid_words: list[str] = [
    word for word in words
    if len(word) >= 4
        and required_letter in word
        and set(word).issubset(letter_set)
]
valid_words.sort(reverse=True, key=lambda word: len(word))

for word in valid_words:
    print(word)
