from fastapi import APIRouter

from app.services.ai.candidate_evaluator import evaluate_candidate
from app.schemas.ai import CandidateEvaluationResponse

from app.schemas.ats import ATSResponse
from app.services.ai.ats_scorer import score_resume

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

@router.post(
    "/evaluate-candidate",
    response_model=CandidateEvaluationResponse
)
def evaluate(profile: dict):

    result = evaluate_candidate(profile)

    return result

@router.post(
    "/ats-score",
    response_model=ATSResponse
)
def ats_score(resume: dict):

    result = score_resume(resume)

    return result