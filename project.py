import random

MOVES = ["rock", "paper", "scissors"]
WIN_RULES = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def get_player_move():
    valid_inputs = {
        "rock": "rock",
        "r": "rock",
        "paper": "paper",
        "p": "paper",
        "scissors": "scissors",
        "s": "scissors",
    }

    while True:
        choice = input("Choose Rock, Paper, or Scissors (or type quit to exit): ").strip().lower()
        if choice in {"quit", "exit", "q"}:
            return None
        move = valid_inputs.get(choice)
        if move:
            return move
        print("Please enter Rock, Paper, or Scissors")


def get_ai_move():
    return random.choice(MOVES)


def determine_winner(player_move, ai_move):
    if player_move == ai_move:
        return "tie"
    if WIN_RULES[player_move] == ai_move:
        return "player"
    return "ai"


def play_round():
    player_move = get_player_move()
    if player_move is None:
        return None, None

    ai_move = get_ai_move()
    print(f"You chose: {player_move.capitalize()}")
    print(f"AI chose: {ai_move.capitalize()}")

    winner = determine_winner(player_move, ai_move)
    if winner == "tie":
        print("It's a tie!")
    elif winner == "player":
        print("You win this round!")
    else:
        print("AI wins this round!")

    return winner, (player_move, ai_move)


def main():
    print("Welcome to Rock, Paper, Scissors!")
    player_score = 0
    ai_score = 0
    rounds_played = 0

    while True:
        result, moves = play_round()
        if result is None:
            print("Exiting game.")
            break

        rounds_played += 1
        if result == "player":
            player_score += 1
        elif result == "ai":
            ai_score += 1

        print(f"Score -> You: {player_score} | AI: {ai_score}")

        again = input("Play again? [Y/n]: ").strip().lower()
        if again and again not in {"y", "yes"}:
            print("Thanks for playing!")
            break

    if rounds_played > 1:
        print(f"Final score after {rounds_played} round(s): You {player_score} - AI {ai_score}")


if __name__ == "__main__":
    main()
