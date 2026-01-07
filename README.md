# Rock–Paper–Scissors–Plus AI Referee

## Overview

This project implements a **minimal AI Game Referee chatbot** for the game **Rock–Paper–Scissors–Plus**.
The game is played between a user and a bot for a maximum of **3 rounds**.

**Special rules:**
- Moves: `rock`, `paper`, `scissors`, `bomb`
- Each player can use **bomb only once**
- **Bomb beats all moves**
- **Bomb vs bomb = draw**
- **Invalid input wastes the round**

The implementation focuses on **correct logic, state persistence, clear agent boundaries, and use of ADK-style tooling**, as required by the assignment.

---

## State Model

Game state is explicitly modeled and persisted across turns using structured variables.

The state tracks:
- `round` – current round number
- `max_rounds` – fixed at 3
- `user_score` and `bot_score`
- `user_bomb_used` and `bot_bomb_used`
- `game_over` – whether the game has ended

This ensures:
- No round exceeds the 3-round limit
- Bomb usage is enforced correctly
- State persists across turns, not recomputed each time

---

## Agent and Tool Design

### Tools (`tools.py`)

Game logic is separated into reusable tools:

- **`resolve_round`**
  - Determines the winner of a round
  - Implements bomb rules and standard Rock–Paper–Scissors logic
  - Returns a structured `RoundResult` using Pydantic

- **Bot move selection**
  - Randomly selects moves
  - Ensures bomb is used only once by the bot

Invalid user input is handled gracefully and **wastes the round**, as required.

### Agent (`agent.py`)

A minimal **ADK-style agent** is defined to represent the referee role.
The agent exposes game tools and represents the reasoning boundary, while:

- No heavy prompting is used
- All deterministic game logic lives in tools
- User interaction is handled in `main.py`

This keeps agent behavior **clear, testable, and bounded**.

---

## Game Flow (`main.py`)

1. Print game rules (≤ 5 lines)
2. Prompt user for input
3. Generate bot move
4. Resolve the round using tools
5. Update scores and state
6. Print round outcome and explanation
7. Automatically end after 3 rounds
8. Display final result

The game **never crashes**, even on invalid input.

---

## Tradeoffs

- Using **Pydantic models** adds clarity and correctness but increases verbosity slightly
- The agent is intentionally lightweight to keep logic deterministic and debuggable
- CLI interaction is chosen over UI to focus on reasoning and state modeling

---

## What I Would Improve With More Time

- Add structured JSON logging for each round
- Introduce difficulty levels for bot behavior
- Build a simple web or chat UI
- Add replay or multiplayer support

---

## Files Included

- `main.py` – Game loop and user interaction
- `tools.py` – Game logic and validation
- `agent.py` – AI referee agent definition
- `README.md` – Design and explanation
