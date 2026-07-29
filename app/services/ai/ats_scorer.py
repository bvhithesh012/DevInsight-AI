from app.services.ai.gemini_service import generate_response
from app.services.ai.response_parser import parse_ai_response
from app.services.ai.prompt_builder import build_ats_prompt


def score_resume(resume_data: dict):
    """
    Generates an ATS score for the given resume using Gemini AI.
    """

    # Build the ATS prompt
    prompt = build_ats_prompt(resume_data)

    # Generate AI response
    response = generate_response(prompt)

    # Parse and return JSON response
    return parse_ai_response(response)