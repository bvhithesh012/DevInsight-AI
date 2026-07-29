from app.services.ai.gemini_service import generate_response
from app.services.ai.response_parser import parse_ai_response
from app.services.ai.prompt_builder import build_candidate_evaluation_prompt


def evaluate_candidate(candidate_profile: dict):
    """
    Evaluates a candidate profile using Gemini AI.
    """

    # Build the prompt
    prompt = build_candidate_evaluation_prompt(candidate_profile)

    # Generate AI response
    response = generate_response(prompt)

    # Parse and return JSON response
    return parse_ai_response(response)