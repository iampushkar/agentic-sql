"""Agent module for the Insightly agent."""

import logging
import warnings
from google.adk import Agent
from .config import config
from .prompts import GLOBAL_INSTRUCTION, INSTRUCTION
from conversational.tools.connector import executeQuery

warnings.filterwarnings("ignore", category=UserWarning, module=".*pydantic.*")

configs = config

# configure logging __name__
logger = logging.getLogger(__name__)


root_agent = Agent(
    name="sql_agent",
    model=configs.MODEL_NAME,
    global_instruction=GLOBAL_INSTRUCTION,
    instruction=INSTRUCTION,
    tools=[
        executeQuery
    ]
)