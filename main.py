
from agent import game_agent
from tools import (
    GameState,
    validate_move,
    resolve_round,
    update_game_state,
    get_bot_move
)

# Function to print rules (≤ 5 lines)
def print_rules():
    print("Rock–Paper–Scissors–Plus")
    print("Best of 3 rounds")
    print("Moves: rock, paper, scissors, bomb (once per game)")
    print("Bomb beats all; bomb vs bomb = draw")
    print("Invalid input wastes the round")

# Function to print round summary
def print_round_summary(state, round_result):
    print(f"\nRound {state.round - 1} Result:")
    print(f"You played: {round_result.user_move}")
    print(f"Bot played: {round_result.bot_move}")
    print(f"Winner: {round_result.winner}")
    print(round_result.explanation)
    print(f"Score → You: {state.user_score} | Bot: {state.bot_score}")

# Function to print final result
def print_final_result(state):
    print("\n=== Game Over ===")
    if state.user_score > state.bot_score:
        print("Final Result: You win")
    elif state.bot_score > state.user_score:
        print("Final Result: Bot wins")
    else:
        print("Final Result: It's a draw")

def main():
    state = GameState()
    print_rules()

    while not state.game_over:
        user_input = input(f"\nRound {state.round} - Enter your move: ").strip().lower()

        # Validate user move
        validation = validate_move(user_input, state.user_bomb_used)

        if not validation.valid:
            print(validation.reason)
            state = update_game_state(state, validation, None)
            continue

        # Bot chooses move
        bot_move = get_bot_move(state)

        # Resolve round
        round_result = resolve_round(user_input, bot_move)

        # Update game state
        state = update_game_state(state, validation, round_result)

        print_round_summary(state, round_result)

    print_final_result(state)

if __name__ == "__main__":
    main()
