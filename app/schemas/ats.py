from pydantic import BaseModel
from typing import List


class ATSResponse(BaseModel):
    ats_score: int
    keyword_match: int
    format_score: int
    grammar_score: int
    strengths: List[str]
    weaknesses: List[str]
    recommendations: List[str]