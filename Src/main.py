from pypdf import PdfReader
from Crew.Discovery_Crew import Discovery_crew
from Crew.Decision_Crew import Decision_Crew
import json
def extract_cv_text(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)

    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text

def run():
    cv_text = extract_cv_text(r"F:\Job_Hunter_Agent_Crew\Knowledge\Beshoy Karam cv.pdf")

    inputs = {
        "cv": cv_text,
        "github_link": "https://github.com/beshoy1612",
        "linkedin_link": "https://www.linkedin.com/in/beshoy-karam/",
        "websites":["https://www.linkedin.com/jobs","https://wuzzuf.net"],
        "relevance_threshold":0.7,
        "max_job_age_days": 90
    }

    result = Discovery_crew().crew().kickoff(inputs=inputs)
    print(result)

def run_decision():
    with open("output/profile_analysis.json", "r", encoding="utf-8") as f:
        candidate_profile = json.load(f)

    with open("output/search_job_output.json", "r", encoding="utf-8") as f:
        jobs = json.load(f)

    inputs = {
        "candidate_profile": candidate_profile,
        "jobs": jobs,
        "score":90,
        "recommendation":"Good Match",
        "technical_skills_weight": 90,
        "experience_level_weight": 90,
        "job_responsibilities_weight": 90,
        "career_relevance_weight": 90,
        "location_work_mode_weight": 5
    }
    result = Decision_Crew().crew().kickoff(inputs=inputs)
    print(result)


if __name__ == "__main__":
    # run()
    run_decision()

    #"https://eg.indeed.com","https://www.glassdoor.com","https://forasna.com","https://www.akhtaboot.com","https://www.tanqeeb.com","https://www.gulftalent.com","https://www.jobzella.com" ,,"https://remoteok.com","https://weworkremotely.com"