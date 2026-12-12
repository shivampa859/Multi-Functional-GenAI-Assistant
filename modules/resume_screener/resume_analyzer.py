
from core.chains import create_chain, run_chain
from core.prompt_manager import get_resume_screener_prompt
from modules.resume_screener.resume_parser import extract_resume_text
from modules.resume_screener.skill_extractor import (
    extract_skills,
    extract_required_skills,
    compare_skills
)


def get_resume_analysis_chain():
    system_prompt, human_prompt = get_resume_screener_prompt()

    return create_chain(
        system_prompt=system_prompt,
        human_prompt=human_prompt,
        temperature=0.2,
        max_output_tokens=4096
    )


def analyze_resume(resume_text, job_description):
    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    resume_skills = extract_skills(resume_text)
    required_skills = extract_required_skills(job_description)

    skill_comparison = compare_skills(
        resume_skills,
        required_skills
    )

    chain = get_resume_analysis_chain()

    ai_analysis = run_chain(
        chain,
        {
            "resume_text": resume_text,
            "job_description": job_description
        }
    )

    return {
        "ai_analysis": ai_analysis,
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "skill_comparison": skill_comparison
    }


def analyze_resume_file(file_path, job_description):
    resume_text = extract_resume_text(file_path)

    result = analyze_resume(
        resume_text=resume_text,
        job_description=job_description
    )

    result["resume_text"] = resume_text

    return result
