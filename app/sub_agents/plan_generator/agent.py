from google.adk.agents import LlmAgent
from google.adk.tools import google_search

from . import prompt
from ...config import config

plan_generator = LlmAgent(
    model=config.worker_model,
    name="plan_generator",
    description="Generates or refine the existing 5 line action-oriented research plan, using minimal search only for topic clarification.",
    instruction=prompt.PLAN_GENERATOR_PROMPT,
    tools=[google_search],
)