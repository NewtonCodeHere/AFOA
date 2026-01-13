from flask import Flask, render_template, request, redirect, url_for, flash
import os
import pandas as pd
# Import your custom modules from the src folder
from src.extract_requirements import extract_text_from_doc, extract_requirements_with_llm
from src.extract_proposal import extract_text, extract_proposal_details
from src.compare_and_validate import compare_documents

app = Flask(__name__)
app.secret_key = "afoa_secret_key"
UPLOAD_FOLDER = 'documents/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    # Load active proposals from the scraped Excel file
    try:
        df = pd.read_excel('data/active_proposals.xlsx')
        proposals = df.to_dict(orient='records')
    except Exception:
        proposals = []
    return render_template('index.html', proposals=proposals)

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        # Get files from the form
        req_file = request.files.get('requirement_doc')
        prop_file = request.files.get('proposal_doc')
        
        if req_file and prop_file:
            req_path = os.path.join(app.config['UPLOAD_FOLDER'], req_file.filename)
            prop_path = os.path.join(app.config['UPLOAD_FOLDER'], prop_file.filename)
            req_file.save(req_path)
            prop_file.save(prop_path)
            
            # Step 1: Extract Requirements
            req_text = extract_text_from_doc(req_path)
            req_data = extract_requirements_with_llm(req_text)
            
            # Step 2: Extract Proposal
            prop_text = extract_text(prop_path)
            prop_data = extract_proposal_details(prop_text)
            
            # Step 3: Validate
            validation_result = compare_documents(req_data, prop_data)
            
            return render_template('result.html', result=validation_result)
            
    return render_template('upload.html')

if __name__ == '__main__':
    app.run(debug=True)