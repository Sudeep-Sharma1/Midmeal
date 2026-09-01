"""
Pydantic Schemas for Clinical Rules and Medical Conditions
"""

from typing import List, Optional
from pydantic import BaseModel


class ClinicalRuleResponse(BaseModel):
    rule_id: str
    condition_id: str
    predicate: str  # RESTRICTS, REQUIRES, CONTRAINDICATES, BENEFITS_FROM
    target_type: str  # Nutrient or Food
    target_id: str
    threshold_value: Optional[float] = None
    threshold_unit: Optional[str] = None
    weight: float
    evidence_source: str
    rationale: Optional[str] = None

    class Config:
        from_attributes = True


class ConditionDetail(BaseModel):
    condition_id: str
    name: str
    description: str
    guideline_source: str
    key_nutrient_targets: List[str]
    restricted_foods_summary: List[str]
    beneficial_foods_summary: List[str]
