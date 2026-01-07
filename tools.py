from typing import Literal, List
from pydantic import BaseModel
import random

VALID_MOVES = {"rock", "paper", "scissors", "bomb"}
MAX_ROUNDS = 3

# Pydantic Models

class GameState(BaseModel):
    round: int = 1
    max_rounds: int = MAX_ROUNDS
    user_score: int = 0
    bot_score: int = 0
    user_bomb_used: bool = False
    bot_bomb_used: bool = False
    game_over: bool = False


class MoveValidationResult(BaseModel):
    valid: bool
    reason: str
    wasted_round: bool = False


class RoundResult(BaseModel):
    user_move: str
    bot_move: str
    winner: Literal["user", "bot", "draw"]
    explanation: str

# Tool 1: Validate User Move

def validate_move(move: str, bomb_used: bool) -> MoveValidationResult:
    move = move.lower().strip()

    if move not in VALID_MOVES:
        return MoveValidationResult(
            valid=False,
            reason="Invalid move. This round is wasted.",
            wasted_round=True
        )

    if move == "bomb" and bomb_used:
        return MoveValidationResult(
            valid=False,
            reason="Bomb already used. This round is wasted.",
            wasted_round=True
        )

    return MoveValidationResult(valid=True, reason="Valid move.")

# Tool 2: Resolve Round Outcome

def resolve_round(user_move: str, bot_move: str) -> RoundResult:
    # Bomb rules
    if user_move == "bomb" and bot_move == "bomb":
        return RoundResult(
            user_move=user_move,
            bot_move=bot_move,
            winner="draw",
            explanation="Both used bomb. It's a draw."
        )

    if user_move == "bomb":
        return RoundResult(
            user_move=user_move,
            bot_move=bot_move,
            winner="user",
            explanation="Bomb beats all moves."
        )

    if bot_move == "bomb":
        return RoundResult(
            user_move=user_move,
            bot_move=bot_move,
            winner="bot",
            explanation="Bot used bomb. Bomb beats all moves."
        )

    # Standard Rock–Paper–Scissors
    if user_move == bot_move:
        return RoundResult(
            user_move=user_move,
            bot_move=bot_move,
            winner="draw",
            explanation="Both chose the same move."
        )

    win_map = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }

    if win_map[user_move] == bot_move:
        return RoundResult(
            user_move=user_move,
            bot_move=bot_move,
            winner="user",
            explanation=f"{user_move} beats {bot_move}."
        )

    return RoundResult(
        user_move=user_move,
        bot_move=bot_move,
        winner="bot",
        explanation=f"{bot_move} beats {user_move}."
    )

# Tool 3: Update Game State

def update_game_state(
    state: GameState,
    validation: MoveValidationResult,
    round_result: RoundResult | None
) -> GameState:

    # If invalid input, waste round
    if not validation.valid:
        state.round += 1
    else:
        # Update bomb usage
        if round_result.user_move == "bomb":
            state.user_bomb_used = True
        if round_result.bot_move == "bomb":
            state.bot_bomb_used = True

        # Update scores
        if round_result.winner == "user":
            state.user_score += 1
        elif round_result.winner == "bot":
            state.bot_score += 1

        state.round += 1

    # End game automatically
    if state.round > state.max_rounds:
        state.game_over = True

    return state

# Bot Move

def get_bot_move(state: GameState) -> str:
    moves = list(VALID_MOVES)

    if state.bot_bomb_used:
        moves.remove("bomb")

    return random.choice(moves)
