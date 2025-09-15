from langchain.llms import Ollama

def generate_tailored_resume(resume_data, job_data):
    prompt = (
        "Using the resume data and job description below, tailor the resume to match the job requirements.\n"
        "Ensure the output is ATS-friendly and includes relevant keywords.\n\n"
        f"Resume Data:\n{resume_data}\n\n"
        f"Job Description:\n{job_data}\n\n"
        "Tailored Resume:"
    )

    llm = Ollama(model="gemma:3b")
    return llm.invoke(prompt)