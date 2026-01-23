#Problem understanding Agent's output schema

from pydantic import BaseModel
from typing import List, Optional


class ProblemUnderstanding(BaseModel):
    has_problem: bool
    problem_type: str
    key_metrics: List[str]
    time_focus: str
    segments_of_interest: List[str]
    analysis_goals: List[str]
    success_definition: Optional[str]
    assumptions: List[str]
