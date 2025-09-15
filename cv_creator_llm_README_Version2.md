# CV Creator with LLM

This project helps you extract information from a resume (PDF), parse a job description (TXT), generate a tailored resume using an LLM (Ollama + LangChain), and provide ATS feedback. The generated resume is saved as a DOCX file.

---

## **Project Structure**

```
cv_creator_llm/
├── main.py
├── modules/
│   ├── resume_extractor.py
│   ├── job_parser.py
│   ├── resume_tailor.py
│   ├── ats_feedback.py
│   └── file_utils.py
├── templates/
│   └── resume_template.docx
├── data/
│   ├── user_resume.pdf
│   └── job_description.txt
├── output/
│   └── tailored_resume.docx
├── requirements.txt
├── README.md
```

---

## **Step-by-Step Guide**

### 1. **Install Ollama**

Ollama is required to run local LLM models.  
Follow instructions for your OS: [Ollama Installation Guide](https://ollama.com/download)

After installation, start Ollama:

```sh
ollama serve
```

### 2. **Install Python & Dependencies**

Ensure you have Python 3.8 or later.

Install dependencies (in your project folder):

```sh
pip install -r requirements.txt
```

### 3. **Download Ollama Model**

This project uses the `gemma:3b` model. Download it:

```sh
ollama pull gemma:3b
```

### 4. **Prepare Data and Template**

- Place your resume PDF in `data/user_resume.pdf`
- Place the job description (TXT) in `data/job_description.txt`
- Place a DOCX resume template in `templates/resume_template.docx`  
  *(You can use a blank Word document or your own template)*

### 5. **Run the Script**

From the project root, run:

```sh
python main.py
```

### 6. **Review Output**

- The tailored resume will be saved to `output/tailored_resume.docx`
- ATS feedback will be printed in your terminal

---

## **Troubleshooting**

- **Ollama Not Found:**  
  Make sure Ollama is installed and running (`ollama serve`).

- **Model Not Found:**  
  Run `ollama pull gemma:3b` to download the model.

- **PDF/Text Extraction Issues:**  
  Ensure your PDF and TXT files are readable and properly formatted.

- **Windows DOCX Issues:**  
  If you get errors with `python-docx`, ensure you have a valid DOCX template.

---

## **Customization**

- You can modify prompts in `modules/*.py` for more specific extraction or tailoring.
- Swap out the model name in each module if you want to use a different Ollama model.

---

## **License**

MIT

---

## **Acknowledgements**

- [Ollama](https://ollama.com/)
- [LangChain](https://python.langchain.com/)
- [pdfplumber](https://github.com/jsvine/pdfplumber)
- [python-docx](https://python-docx.readthedocs.io/)