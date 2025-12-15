
# AI Resume Checker

### Enhanced Features:
- **Resume Analysis**: Upload PDF resume for comprehensive scoring
- **Resume Enhancement**: AI-powered resume improvement for 100/100 score
- **PDF Generation**: Download enhanced resume as structured PDF
- **Job Matching**: Match resume against job descriptions with percentage compatibility
- **ATS Optimization**: Get suggestions to improve Applicant Tracking System compatibility
- **Structure Analysis**: Analyze resume sections and readability
- **Resume Templates**: Get industry-specific resume templates
- **Interactive Frontend**: Simple web interface for testing

### Run the API:
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

### Endpoints:
- `POST /upload_resume` - Upload PDF for analysis
- `POST /enhance_resume` - AI-powered resume enhancement
- `POST /download_resume_pdf` - Generate structured PDF from resume text
- `POST /job_match` - Match resume with job description
- `POST /ats_optimize` - Get ATS optimization suggestions
- `GET /templates` - Get resume templates by industry
- `POST /structure_analysis` - Analyze resume structure
- `GET /` - API documentation and frontend

### User Interface:
Visit `http://127.0.0.1:8000/` for the modern web interface with tabs for all features.

### API Documentation:
Visit `http://127.0.0.1:8000/docs` for interactive API documentation.
