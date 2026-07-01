from functools import cache
from pickle import load


with open("allowed_guesses.txt", "r") as f:
    allowed_guesses: list[str] = f.read().splitlines()

with open("possible_answers.txt", "r") as f:
    possible_answers: list[str] = f.read().splitlines()

with open("pattern_lookup.pkl", "rb") as f:
    pattern_lookup: dict[str, dict[str, int]] = load(f)


@cache
def find_best_guess(remaining_answers: tuple[str, ...]) -> str:
    best_score: float = 10**10
    best_guess: str = ""

    for guess in allowed_guesses:
        score: float = 0
        memo: dict[int, int] = {}

        lookup: dict[str, int] = pattern_lookup[guess]
        for answer in remaining_answers:
            pattern: int = lookup[answer]
            if pattern not in memo:
                memo[pattern] = len(
                    [p for p in remaining_answers if lookup[p] == pattern]
                )
            score += memo[pattern]

            if score > best_score:
                break
        else:
            if guess in remaining_answers:
                score -= 0.5

            if score < best_score:
                best_score = score
                best_guess = guess
    return best_guess


def filter_remaining_answers(guess: str, pattern: int, remaining_answers: tuple[str, ...]):
    lookup: dict[str, int] = pattern_lookup[guess]
    return [answer for answer in remaining_answers if lookup[answer] == pattern]
