from pydantic import BaseModel
from typing import List


class CandidateEvaluationResponse(BaseModel):
    overall_score: int
    technical_strengths: List[str]
    weaknesses: List[str]
    missing_skills: List[str]
    project_evaluation: str
    github_evaluation: str
    resume_quality: str
    hiring_recommendation: str
    improvement_suggestions: List[str]