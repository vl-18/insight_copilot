## Critic Agent's Output schema

from pydantic import BaseModel
from typing import List


class CriticInsight(BaseModel):
    title: str
    final_decision: str  # accept | revise | reject
    reasoning: str
    impact_score: float  # 0 to 1
    confidence_adjusted: float  # 0 to 1


class RejectedInsight(BaseModel):
    title: str
    reason: str


class CriticOutput(BaseModel):
    validated_insights: List[CriticInsight]
    rejected_insights: List[RejectedInsight]
    assumptions_and_limitations: List[str]
