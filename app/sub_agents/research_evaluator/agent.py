from google.adk.agents import LlmAgent

from . import prompt
from ...config import config
from ...schemas import Feedback

research_evaluator = LlmAgent(
    model=config.critic_model,
    name="research_evaluator",
    description="Critically evaluates research and generates follow-up queries.",
    instruction=prompt.RESEARCH_EVALUATOR_PROMPT,
    output_schema=Feedback,
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
    output_key="research_evaluation",
)

