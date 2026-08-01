def build_candidate_evaluation_prompt(candidate_profile: dict) -> str:
    return f"""
You are an expert technical recruiter.

Analyze the following candidate profile.

Candidate Profile:
{candidate_profile}

Return ONLY valid JSON.

Do NOT return markdown.
Do NOT return explanation.
Do NOT wrap JSON inside ```.

Use this exact structure:

{{
  "overall_score": 0,
  "technical_strengths": [],
  "weaknesses": [],
  "missing_skills": [],
  "project_evaluation": "",
  "github_evaluation": "",
  "resume_quality": "",
  "hiring_recommendation": "",
  "improvement_suggestions": []
}}
"""


def build_ats_prompt(resume_data: dict) -> str:
    return f"""
You are an ATS (Applicant Tracking System).

Analyze this resume.

Resume:
{resume_data}

Return ONLY valid JSON.

{{
  "ats_score": 0,
  "keyword_match": 0,
  "format_score": 0,
  "grammar_score": 0,
  "strengths": [],
  "weaknesses": [],
  "recommendations": []
}}
"""
def build_skill_gap_prompt(candidate_profile: dict) -> str:
    return f"""
You are an experienced technical recruiter and career mentor.

Analyze the candidate profile below and identify missing technical skills.

Candidate Profile:
{candidate_profile}

Return ONLY valid JSON.

Do NOT return markdown.
Do NOT add explanations.

Use this structure exactly:

{{
    "missing_skills": [],
    "recommended_skills": [],
    "learning_priority": [],
    "estimated_learning_time": "",
    "career_advice": ""
}}
"""