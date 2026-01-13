# extract_requirements.py
import json
import fitz
import docx
import ollama

REQUIREMENT_DOC_PATH = r"documents/sample_requirement.docx"

def extract_text_from_doc(file_path):
    if file_path.endswith(".pdf"):
        text = ""
        with fitz.open(file_path) as pdf:
            for page in pdf:
                text += page.get_text()
        return text
    elif file_path.endswith(".docx"):
        doc = docx.Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])
    elif file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    else:
        raise ValueError("Unsupported file type.")

def extract_requirements_with_llm(text):
    prompt = f"""
    You are an expert government project analyzer. You will extract only the *submission-related requirements* from the following document.
    ### INSTRUCTIONS
    - Extract requirements relevant to proposal submission or evaluation only.
    - Ignore administrative or institutional details not related to proposal preparation.
    - Categorize under: - "Eligibility" - "Submission Requirements" - "Deliverables" - "Deadlines" - "Funding/Support Details" - "Evaluation Criteria"
    - Return output strictly as JSON.
    
    ### FEW-SHOT EXAMPLE
    Example Output: {{ "Eligibility": ["Recognized Indian institutions"], "Submission Requirements": ["Objectives", "Budget plan"], "Deadlines": ["30 June 2025"] }}
    
    ### Now extract from this document:
    {text}
    """
    response = ollama.chat(model="llama3.1:8b-instruct-q4_0", messages=[
        {"role": "system", "content": "You are a precise information extraction assistant."},
        {"role": "user", "content": prompt}
    ])
    
    if isinstance(response, dict) and "message" in response:
        content = response["message"].get("content", "").strip()
    elif "output" in response:
        content = response["output"].strip()
    else:
        content = str(response).strip()
        
    try:
        start = content.find("{")
        end = content.rfind("}") + 1
        json_str = content[start:end]
        return json.loads(json_str)
    except Exception:
        print("Model did not return valid JSON. Here's the raw output:\n", content)
        return {}

if __name__ == "__main__":
    text = extract_text_from_doc(REQUIREMENT_DOC_PATH)
    result = extract_requirements_with_llm(text)
    with open("data/requirements_extracted.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print("Extracted requirements saved to data/requirements_extracted.json")