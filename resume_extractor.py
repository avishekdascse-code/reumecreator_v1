import pdfplumber
from langchain.llms import Ollama

def extract_resume_data(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        text = "\n".join(page.extract_text() for page in pdf.pages if page.extract_text())

    prompt = (
        "Extract the following fields from this resume: name, contact, education, experience, skills, achievements.\n\n"
        f"Resume:\n{text}"
    )

    llm = Ollama(model="gemma:3b")
    return llm.invoke(prompt)