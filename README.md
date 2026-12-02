# HireLens AI – Intelligent Resume Screening & Job Matching Platform

HireLens AI is an AI-powered resume screening and job matching platform built using Python, Natural Language Processing (NLP), TF-IDF and cosine similarity.

The application helps recruiters analyze multiple resumes against a job description, calculate matching scores, identify candidate skills, detect missing skills and rank candidates through an interactive Streamlit dashboard.

## Features

- **Resume Parsing:** Extracts text from PDF and DOCX resumes.
- **Job Description Analysis:** Accepts recruiter-provided job descriptions.
- **TF-IDF Similarity:** Calculates textual similarity between resumes and job descriptions using cosine similarity.
- **Skill Extraction:** Identifies technical and soft skills using a predefined skill dictionary.
- **Skill Gap Analysis:** Displays matched and missing skills for each candidate.
- **Candidate Ranking:** Ranks candidates based on an overall matching score.
- **Interactive Dashboard:** Displays candidate statistics, matching scores and visualizations.
- **CSV Export:** Allows recruiters to export screening results.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend / Dashboard | Streamlit |
| NLP | TF-IDF |
| Similarity Algorithm | Cosine Similarity |
| Machine Learning Library | Scikit-learn |
| Data Processing | Pandas |
| PDF Processing | PyMuPDF |
| DOCX Processing | python-docx |
| Visualization | Plotly |

## Project Structure

```text
HireLens-AI/
│
├── app.py
├── matching_engine.py
├── resume_parser.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── uploads/
└── venv/
```

## How It Works

1. The recruiter enters a job description.
2. Multiple candidate resumes are uploaded in PDF or DOCX format.
3. HireLens AI extracts text from each resume.
4. TF-IDF vectorization and cosine similarity calculate textual relevance.
5. The system identifies required, matched and missing skills.
6. An overall matching score is calculated using:
   - 50% TF-IDF similarity score
   - 50% Skill match percentage
7. Candidates are ranked and displayed in the dashboard.
8. Screening results can be exported as a CSV file.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/deepxotechie/HireLens-AI.git
cd HireLens-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## Matching Methodology

HireLens AI combines two scoring methods:

**1. Text Similarity Score**

TF-IDF converts resume and job description text into numerical vectors. Cosine similarity measures how closely the two documents are related.

**2. Skill Match Percentage**

The system compares skills identified in the job description against skills extracted from the candidate's resume.

**Overall Matching Score:**

`Overall Score = (0.5 × Similarity Score) + (0.5 × Skill Match Percentage)`

## Current Limitations

- Skill extraction uses a predefined dictionary and may miss unlisted skills or variations.
- Scanned resumes without extractable text are not currently supported.
- TF-IDF similarity measures textual relevance, not actual candidate capability or hiring probability.
- The matching score should support recruiter review, not replace human hiring decisions.

## Future Enhancements

- Advanced NLP-based skill extraction.
- Semantic resume matching using transformer models.
- AI-powered candidate recommendations.
- Experience and education analysis.
- Improved resume classification.
- Automated screening report generation.

## Author

**DEEPAKKUMAR S.**

GitHub: https://github.com/deepxotechie

---

*HireLens AI – Making Resume Screening Smarter and More Efficient.*