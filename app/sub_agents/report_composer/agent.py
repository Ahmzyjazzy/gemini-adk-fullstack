from google.adk.agents import LlmAgent

from . import prompt
from ...config import config
from ...utils import citation_replacement_callback

report_composer = LlmAgent(
    model=config.critic_model,
    name="report_composer_with_citations",
    include_contents="none",
    description="Transforms research data and a markdown outline into a final, cited report.",
    instruction=prompt.REPORT_COMPOSER_PROMPT,
    output_key="final_cited_report",
    after_agent_callback=citation_replacement_callback,
)
