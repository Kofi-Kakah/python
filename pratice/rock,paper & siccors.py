import random


CHOICES = ("rock", "paper", "scissors")


def get_winner(player, computer):
    if player == computer:
        return "tie"
    if (player, computer) in (("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")):
        return "player"
    return "computer"


def play_game():
    player_score = 0
    computer_score = 0

    print("Rock, Paper, Scissors!")
    print("First to 3 points wins. Type 'q' to quit.\n")

    while player_score < 3 and computer_score < 3:
        player = input("Choose rock, paper, or scissors: ").strip().lower()

        if player in ("q", "quit"):
            print("Thanks for playing!")
            return
        if player not in CHOICES:
            print("Please enter rock, paper, or scissors.\n")
            continue

        computer = random.choice(CHOICES)
        print(f"You chose {player}; the computer chose {computer}.")

        winner = get_winner(player, computer)
        if winner == "tie":
            print("It's a tie!")
        elif winner == "player":
            player_score += 1
            print("You win this round!")
        else:
            computer_score += 1
            print("The computer wins this round!")

        print(f"Score — You: {player_score} | Computer: {computer_score}\n")

    if player_score == 3:
        print("You won the game!")
    else:
        print("The computer won the game!")


if __name__ == "__main__":
    play_game()
