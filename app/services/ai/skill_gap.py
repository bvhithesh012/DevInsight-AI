from app.services.ai.gemini_service import generate_response
from app.services.ai.response_parser import parse_ai_response
from app.services.ai.prompt_builder import build_skill_gap_prompt


def analyze_skill_gap(candidate_profile: dict):
    """
    Analyze the candidate's skill gaps using Gemini AI.
    """

    # Build prompt
    prompt = build_skill_gap_prompt(candidate_profile)

    # Generate response
    response = generate_response(prompt)

    # Parse JSON
    return parse_ai_response(response)