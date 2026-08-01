from typing import List

from pydantic import BaseModel


class SkillGapResponse(BaseModel):
    missing_skills: List[str]
    recommended_skills: List[str]
    learning_priority: List[str]
    estimated_learning_time: str
    career_advice: str