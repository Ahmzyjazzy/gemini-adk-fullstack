from google.adk.agents import LlmAgent

from . import prompt
from ...config import config

section_planner = LlmAgent(
    model=config.worker_model,
    name="section_planner",
    description="Breaks down the research plan into a structured markdown outline of report sections.",
    instruction=prompt.SECTION_PLANNER_PROMPT,
    output_key="report_sections",
)

