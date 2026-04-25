# main.py
import game_logic

def run_game():
    print("--- Welcome to Rock, Paper, Scissors! ---")
    
    while True:
        print("\nEnter your move (rock, paper, scissors) or 'quit' to stop:")
        user_choice = input("> ").lower()

        if user_choice == 'quit':
            print("Thanks for playing!")
            break

        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid input! Please type rock, paper, or scissors.")
            continue

        # Get the computer's move
        comp_choice = game_logic.get_computer_choice()
        print(f"Computer chose: {comp_choice}")

        # Determine and print result
        result = game_logic.determine_winner(user_choice, comp_choice)
        print(result)

if __name__ == "__main__":
    run_game()