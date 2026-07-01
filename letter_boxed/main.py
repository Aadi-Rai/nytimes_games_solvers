with open("common_words.txt", "r") as f:
    words: list[str] = f.read().splitlines()


letters: list[str] = ["YIU", "NKT", "FOC", "DES"]
letters_dict: dict[str, int] = {
    letter: i for i, q in enumerate(letters) for letter in q
}
letters_set: set[str] = set(letters_dict.keys())

possible_words: list[str] = []
for word in words:
    if len(word) < 4 or not set(word).issubset(letters_set):
        continue
    for i in range(len(word) - 1):
        if letters_dict[word[i]] == letters_dict[word[i + 1]]:
            break
    else:
        possible_words.append(word)
possible_words.sort(reverse=False, key=lambda x: len(set(x)))


solutions: list[list[str]] = []
def search(
    remaining_letters: set[str],
    allowed_words: list[str],
    maximum_words: int,
    current_words: list[str] | None = None,
) -> None:
    global solutions

    if current_words is None:
        current_words = []

    if len(current_words) > maximum_words:
        return
    if len(remaining_letters) == 0:
        solutions.append(current_words)
        return

    if current_words:
        new_allowed_words = [word for word in allowed_words if word[0] == current_words[-1][-1]]
    else:
        new_allowed_words = allowed_words

    for word in new_allowed_words:
        search(
            remaining_letters - set(word),
            allowed_words,
            maximum_words,
            current_words + [word],
        )


search(letters_set, possible_words, 3)
for sol in solutions:
    print(sol)
