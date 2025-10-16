# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Original source: https://github.com/google/adk-samples/blob/main/python/agents/gemini-fullstack/app/agent.py
# Remixed by: Ahmed Olanrewaju (@Ahmzyjazzy)
# Date: 2025-10-12


from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

from .config import config
from . import prompt
from .sub_agents.research_pipeline import research_pipeline
from .sub_agents.plan_generator import plan_generator

student_research_planner_agent = LlmAgent(
    name="student_research_planner_agent",
    model=config.worker_model,
    description="This is a research report primary assistant for final year students in Nigeria tertiary institutions. It collaborates with the user to create a research plan, and then executes it upon approval.",
    instruction=prompt.RESEARCH_PLANNING_PROMPT,
    sub_agents=[research_pipeline],
    tools=[AgentTool(plan_generator)],
    output_key="research_plan",
)

root_agent = student_research_planner_agent
