from search_functions import (
    filter_remaining_answers,
    find_best_guess,
    possible_answers,
)


class Game:
    def __init__(self) -> None:
        self.remaining_answers: list[str] = possible_answers
        self.turn: int = 1

    def update(self, guess: str, pattern: int) -> None:
        self.turn += 1
        self.remaining_answers = filter_remaining_answers(
            guess, pattern, tuple(self.remaining_answers)
        )

    def find_best_guess(self) -> str:
        if self.turn == 1:
            return "roate"
        return find_best_guess(tuple(self.remaining_answers))


game = Game()
for i in range(6):
    guess: str = game.find_best_guess()
    print("guess " + guess)
    game.update(guess, int(input("enter pattern: "), base=3))
    if len(game.remaining_answers) == 1:
        print(game.remaining_answers[0])
        break
