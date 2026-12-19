import cmd
import random


class NumberGuessingGame(cmd.Cmd):
    def __init__(self):
        super().__init__()
        self.dificulties = {
            "1": ("Easy", 10),
            "2": ("Medium", 5),
            "3": ("Hard", 3),
        }

        self.number = random.randint(1, 100)
        self.chances = 0
        self.welcome()
        self.select_difficulty()

    def welcome(self):
        print("Welcome to the Number Guessing Game!")
        print("I'm thinking of a number between 1 and 100.")

    def precmd(self, line: str) -> str:
        command, sep, rest = line.strip().partition(" ")
        return command.replace("-", "_") + sep + rest

    def do_help(self, arg) -> None:
        print("================================================================")
        print("play | quit | select-difficulty")

    def select_difficulty(self):
        print("\nPlease select the difficulty level:")
        for key, (name, chances) in self.dificulties.items():
            print(f"{key}. {name} ({chances} chances)")

        while True:
            choice = input("\nEnter your choice: ").strip()
            if choice in self.dificulties:
                name, self.chances = self.dificulties[choice]
                print(f"\nGreat! You selected the {name} difficulty level.")
                print(f"You have {self.chances} chances to guess the correct number.")
                break
            print("Invalid choice. Please enter 1, 2, or 3.")

    def do_select_difficulty(self, arg):
        self.select_difficulty()

    def do_play(self, arg):
        attempts = 0
        print(self.number)
        while attempts < self.chances:
            try:
                guess = int(input("\nEnter your guess: ").strip())
            except ValueError:
                print("Please enter a number.")
                continue

            attempts += 1

            if guess == self.number:
                print(
                    f"Congratulations! You guessed the correct number in {attempts} attempts."
                )
                return
            elif guess < self.number:
                print(f"Incorrect! The number is greater than {guess}.")
            else:
                print(f"Incorrect! The number is less than {guess}.")

        print(f"\nYou're out of chances. The number was {self.number}.")

    def do_quit(self, arg):
        return True


if __name__ == "__main__":
    NumberGuessingGame().cmdloop()
