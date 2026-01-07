
from google.adk.agents import Agent
from google.adk.models import Gemini
from tools import (
    validate_move,
    resolve_round,
    update_game_state
)

# Define the model
model = Gemini(
    model="gemini-1.5-flash"
)

game_agent = Agent(
    name="rps_plus_referee",
    model=model,
    tools=[
        validate_move,
        resolve_round,
        update_game_state
    ]
)

