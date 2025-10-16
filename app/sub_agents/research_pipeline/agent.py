from google.adk.agents import LoopAgent, SequentialAgent

from ..report_composer import report_composer
from ..research_evaluator import research_evaluator
from ..section_planner import section_planner
from ..section_researcher import section_researcher
from ..enhanced_search_executor import enhanced_search_executor
from ..escalation_checker import EscalationChecker

from ...config import config

research_pipeline = SequentialAgent(
    name="research_pipeline",
    description="Executes a pre-approved research plan. It performs iterative research, evaluation, and composes a final, cited report.",
    sub_agents=[
        section_planner,
        section_researcher,
        LoopAgent(
            name="iterative_refinement_loop",
            max_iterations=config.max_search_iterations,
            sub_agents=[
                research_evaluator,
                EscalationChecker(name="escalation_checker"),
                enhanced_search_executor,
            ],
        ),
        report_composer,
    ],
)
