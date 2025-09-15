from modules.resume_extractor import extract_resume_data
from modules.job_parser import parse_job_description
from modules.resume_tailor import generate_tailored_resume
from modules.ats_feedback import evaluate_resume
from modules.file_utils import save_as_docx

def main():
    resume_path = "data/user_resume.pdf"
    job_path = "data/job_description.txt"

    # Extract resume and job data using LLM
    resume_data = extract_resume_data(resume_path)
    job_data = parse_job_description(job_path)

    # Generate tailored resume
    tailored_resume = generate_tailored_resume(resume_data, job_data)
    save_as_docx(tailored_resume, "output/tailored_resume.docx")

    # ATS Feedback
    feedback = evaluate_resume(tailored_resume, job_data)
    print("ATS Feedback:\n", feedback)

if __name__ == "__main__":
    main()