from langchain.llms import Ollama

def parse_job_description(file_path):
    with open(file_path, "r") as f:
        jd_text = f.read()

    prompt = (
        "Extract key requirements, responsibilities, and keywords from the following job description:\n\n"
        f"{jd_text}"
    )

    llm = Ollama(model="gemma:3b")
    return llm.invoke(prompt)