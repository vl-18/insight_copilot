# EDA Agent's Output schema

from pydantic import BaseModel
from typing import List, Optional


class ChartPlan(BaseModel):
    type: str
    x: Optional[str]
    y: Optional[str]
    group_by: Optional[str]
    purpose: str


class EDAPlan(BaseModel):
    analysis_type: str
    recommended_analyses: List[str]
    charts: List[ChartPlan]
    group_bys: List[str]
    filters: List[str]
    priority: str
    assumptions: List[str]
