# extract_proposal.py
import json
import fitz
import docx
import ollama

PROPOSAL_DOC_PATH = r"documents/sample_proposal.docx"

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        with fitz.open(file_path) as pdf:
            return "\n".join([p.get_text() for p in pdf])
    elif file_path.endswith(".docx"):
        doc = docx.Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])
    else:
        raise ValueError("Unsupported file type")

def extract_proposal_details(text):
    prompt = f"""
    You are an expert project proposal reviewer. Your task is to extract *proposal content elements* that correspond to expected submission details.
    ### Categories to extract:
    - "Eligibility (of the applicant)"
    - "Proposal Objectives"
    - "Proposed Deliverables"
    - "Timeline / Duration"
    - "Budget / Funding Requirements"
    - "Team Details"
    - "Expected Impact or Outcomes"
    
    ### FEW-SHOT EXAMPLE
    Example Input: "Our project aims to develop low-cost solar sensors for rural India. The duration will be 12 months with funding requested for equipment and staff salaries."
    Example Output: {{ 
        "Eligibility": [], 
        "Proposal Objectives": ["Develop low-cost solar sensors for rural India"], 
        "Proposed Deliverables": [], 
        "Timeline / Duration": ["12 months"], 
        "Budget / Funding Requirements": ["Equipment", "Staff salaries"], 
        "Team Details": [], 
        "Expected Impact or Outcomes": [] 
    }}
    
    ### Now extract from this proposal:
    {text}
    """
    response = ollama.chat(
        model="llama3.1:8b-instruct-q4_0",
        messages=[
            {"role": "system", "content": "You are a structured data extraction expert. Return clean JSON only."},
            {"role": "user", "content": prompt}
        ]
    )
    
    # Handle Ollama’s various response formats
    if isinstance(response, dict) and "message" in response:
        content = response["message"].get("content", "").strip()
    elif "output" in response:
        content = response["output"].strip()
    else:
        content = str(response).strip()
        
    # Extract JSON safely
    try:
        start = content.find("{")
        end = content.rfind("}") + 1
        json_str = content[start:end]
        return json.loads(json_str)
    except Exception:
        print("Model did not return valid JSON. Raw output below:\n", content)
        return {}

if __name__ == "__main__":
    text = extract_text(PROPOSAL_DOC_PATH)
    result = extract_proposal_details(text)
    with open("data/proposal_extracted.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print("Extracted proposal saved to data/proposal_extracted.json")