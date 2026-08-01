from app.services.ai.ats_scorer import score_resume
from app.services.ai.candidate_evaluator import evaluate_candidate
from app.services.ai.skill_gap import analyze_skill_gap


def full_analysis(candidate_profile: dict):
    """
    Runs all AI analyses and combines the results.
    """

    return {
        "ats": score_resume(candidate_profile),
        "evaluation": evaluate_candidate(candidate_profile),
        "skill_gap": analyze_skill_gap(candidate_profile)
    }