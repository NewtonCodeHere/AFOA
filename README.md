# Automated Funding Opportunity Aggregator (AFOA)

The **Automated Funding Opportunity Aggregator (AFOA)** is an AI-powered system designed to
automatically discover funding opportunities from government and institutional websites
and validate research proposals against official call-for-proposal (CFP) requirements
using Large Language Models (LLMs).

This system reduces manual effort, improves proposal compliance, and provides intelligent,
actionable feedback to researchers before final submission.

---

## 🚀 Key Features

- Automated scraping of funding opportunity portals (CSIR, DST, ICMR, MoES)
- Intelligent extraction of proposal requirements from PDF and DOCX documents
- AI-based proposal validation using **LLaMA 3.1 via Ollama**
- Semantic compliance checking (not just keyword matching)
- Compliance score generation with improvement suggestions
- Flask-based web interface
- Fully local processing for data privacy

---

## 🏗️ System Architecture Overview

1. **Web Scraping Module** – Collects active funding calls periodically  
2. **Requirement Extraction Module** – Converts unstructured CFP documents into structured data  
3. **Proposal Parsing Module** – Extracts key proposal components  
4. **AI Validation Engine** – Compares proposal content with requirements using LLM reasoning  
5. **Web Interface** – Displays results through a Flask-based UI  

---

## 📁 Project Structure

AFOA/
├── src/ # Core extraction and validation scripts
├── web/ # Flask web application
├── data/ # Extracted JSON & Excel outputs
├── documents/ # Sample proposal & requirement files
├── screenshots/ # Application UI snapshots
├── report/ # Final project report (PDF)
└── README.md


---

## ⚙️ Technology Stack

- **Programming Language**: Python 3.x  
- **Web Framework**: Flask  
- **LLM Engine**: Ollama (LLaMA 3.1)  
- **NLP Tools**: LangChain, Regular Expressions  
- **Web Scraping**: BeautifulSoup, Requests  
- **Document Parsing**: PyMuPDF, python-docx  
- **Database**: SQLite / MySQL  
- **Output Formats**: JSON, Excel  

---

## 🛠️ Installation

```bash
git clone https://github.com/NewtonCodeHere/AFOA.git
cd AFOA
pip install -r requirements.txt

Usage
Extract Requirements
python src/extract_requirements.py

Extract Proposal
python src/extract_proposal.py

Validate Proposal
python src/compare_and_validate.py

Run Web Application
python web/app.py

📊 Performance Highlights

⏱️ ~97% faster than manual proposal validation

🎯 94% semantic compliance accuracy

🔁 Near real-time funding opportunity updates

📈 Higher proposal acceptance readiness

🔮 Future Enhancements

Proposal ranking and recommendation system

Interactive AI-assisted proposal revision

Analytics dashboard for institutions

Cloud deployment for scalability

Domain-specific LLM fine-tuning

Multilingual proposal validation

👨‍💻 Author

Mani Barathi P (Newton)

📜 License

This project is developed for academic and research purposes.


---

If you want, I can also:
- Generate `requirements.txt`
- Create `.gitignore`
- Optimize README for **recruiters / open-source**
- Add **badges (Python, Flask, AI, LLM)**

Just say the word 🔥

