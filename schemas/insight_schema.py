# Insight Agent's Output schema
from pydantic import BaseModel
from typing import List


class Insight(BaseModel):
    title: str
    finding: str
    evidence: str
    why_it_matters: str
    suggested_action: str
    impact: str  # high | medium | low
    confidence: float  # 0 to 1


class InsightSet(BaseModel):
    insights: List[Insight]
