from langchain.llms import Ollama

def evaluate_resume(resume_text, job_data):
    prompt = (
        "Evaluate the following resume against the job description.\n"
        "Provide feedback on keyword optimization, missing achievements, and ATS compatibility.\n\n"
        f"Resume:\n{resume_text}\n\n"
        f"Job Description:\n{job_data}"
    )

    llm = Ollama(model="gemma:3b")
    return llm.invoke(prompt)