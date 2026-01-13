# compare_and_validate.py
import json
import ollama

REQ_FILE = "data/requirements_extracted.json"
PROP_FILE = "data/proposal_extracted.json"

def compare_documents(req_data, prop_data):
    prompt = f"""
    You are an expert grant reviewer. Compare the extracted *requirements* and *proposal details* given below.
    ### Requirements: {json.dumps(req_data, indent=2)}
    ### Proposal: {json.dumps(prop_data, indent=2)}
    ### Task:
    - Identify whether the proposal satisfies each requirement category.
    - If a requirement is unmet or partially covered, explain what's missing.
    - Provide a summary section: "Overall Compliance Score" (0–100) and "Suggestions for Improvement".
    ### Output Format (strict JSON):
    {{
        "Comparison Results": [ {{ "Category": "Eligibility", "Status": "Met / Partial / Not Met", "Comments": "..." }} ],
        "Overall Compliance Score": 85,
        "Suggestions for Improvement": ["Add clearer descriptions", "Include duration"]
    }}
    """
    response = ollama.chat(
        model="llama3.1:8b-instruct-q4_0",
        messages=[
            {"role": "system", "content": "You are a precise and fair evaluator. Return valid JSON only."},
            {"role": "user", "content": prompt}
        ]
    )
    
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
        print("Model did not return valid JSON. Raw output below:\n", content)
        return {}

if __name__ == "__main__":
    with open(REQ_FILE, "r", encoding="utf-8") as f:
        req_data = json.load(f)
    with open(PROP_FILE, "r", encoding="utf-8") as f:
        prop_data = json.load(f)
        
    result = compare_documents(req_data, prop_data)
    with open("data/validation_feedback.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print("Validation complete. Feedback saved to data/validation_feedback.json")