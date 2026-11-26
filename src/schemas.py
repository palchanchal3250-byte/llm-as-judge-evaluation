from pydantic import BaseModel, Field
from typing import Literal
class CriterionScore(BaseModel):
    score: int = Field(ge=1, le=5)
    rationale: str
class PairwiseVerdict(BaseModel):
    correctness: CriterionScore
    faithfulness: CriterionScore
    completeness: CriterionScore
    instruction_following: CriterionScore
    tone_safety: CriterionScore
    winner: Literal["A","B","TIE"]
    overall_rationale: str
