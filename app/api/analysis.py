from fastapi import APIRouter

from app.services.ai.ai_orchestrator import full_analysis

router = APIRouter(
    prefix="/analysis",
    tags=["Full Analysis"]
)


@router.post("/full-analysis")
def analyze(candidate_profile: dict):
    """
    Runs the complete AI analysis pipeline.
    """

    return full_analysis(candidate_profile)