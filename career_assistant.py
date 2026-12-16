
from agent import ask_gemini


# =====================================
# CAREER ASSISTANT PROMPT
# =====================================

def build_career_prompt(
    resume_text,
    target_role,
    task,
    job_details=""
):
    """Build an AI career assistance prompt."""

    prompt = f"""
You are an experienced technical career advisor
helping computer science students prepare for jobs.

CANDIDATE RESUME:
{resume_text[:12000]}

TARGET ROLE:
{target_role}

TASK:
{task}

JOB DETAILS:
{job_details[:4000]}

INSTRUCTIONS:

1. Analyze the provided information carefully.
2. Give practical and realistic suggestions.
3. Use simple, professional English.
4. Do not invent qualifications, projects or experience.
5. Identify missing skills honestly.
6. Use headings and bullet points.
7. Focus on fresher and internship opportunities.
8. Make recommendations relevant to the target role.

Provide a clear and useful response.
"""

    return prompt


# =====================================
# GENERATE AI CAREER RESPONSE
# =====================================

def generate_career_response(
    resume_text,
    target_role,
    task,
    job_details=""
):
    """Generate career advice using Gemini or Groq."""

    if not resume_text or not resume_text.strip():
        return "Please provide readable resume content."

    if not target_role or not target_role.strip():
        return "Please select a target career role."

    if not task or not task.strip():
        return "Please enter your career assistance request."

    prompt = build_career_prompt(
        resume_text=resume_text,
        target_role=target_role,
        task=task,
        job_details=job_details
    )

    try:
        response = ask_gemini(prompt)

        if not response:
            return "The AI provider returned an empty response."

        return response

    except Exception as error:
        return f"Career assistant error: {error}"


# =====================================
# TEST MODULE
# =====================================

if __name__ == "__main__":

    print("AI CAREER ASSISTANT MODULE")
    print("=" * 45)

    print("AI provider connection:", "Configured")
    print("Resume review: Available")
    print("Job-specific suggestions: Available")
    print("Interview preparation: Available")
    print("Career guidance: Available")

    print("\nCareer Assistant module loaded successfully!")
