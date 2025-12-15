
from fastapi import FastAPI, UploadFile, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pdfplumber
from pydantic import BaseModel
from resume_evaluator import evaluate_resume, match_job_description, optimize_for_ats, get_resume_templates, analyze_resume_structure, enhance_resume_with_gemini
from pdf_generator import generate_resume_pdf
from typing import Optional
import json

app = FastAPI(title="AI Resume Checker", description="Enhanced resume analysis and optimization tool")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class JobDescription(BaseModel):
    job_title: str
    description: str
    required_skills: Optional[list] = []

class ResumeText(BaseModel):
    text: str

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/upload_resume")
async def upload_resume(file: UploadFile):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Upload PDF only")

    try:
        with pdfplumber.open(file.file) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
        
        if not text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from PDF")

        score, improvements, skill_gap = evaluate_resume(text)
        structure_analysis = analyze_resume_structure(text)

        return {
            "score": score,
            "improvements": improvements,
            "skill_gap_analysis": skill_gap,
            "structure_analysis": structure_analysis,
            "word_count": len(text.split()),
            "character_count": len(text)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing resume: {str(e)}")

@app.post("/job_match")
async def job_match(file: UploadFile, job_title: str = "Target Position", job_description: str = ""):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Upload PDF only")
    
    try:
        with pdfplumber.open(file.file) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
        
        job_data = {
            "job_title": job_title,
            "description": job_description,
            "required_skills": []
        }
        
        match_result = match_job_description(text, job_data)
        return match_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error matching job: {str(e)}")

@app.post("/ats_optimize")
async def ats_optimize(resume_data: ResumeText):
    try:
        optimization = optimize_for_ats(resume_data.text)
        return optimization
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error optimizing for ATS: {str(e)}")

@app.get("/templates")
async def get_templates():
    return get_resume_templates()

@app.post("/structure_analysis")
async def structure_analysis(resume_data: ResumeText):
    try:
        analysis = analyze_resume_structure(resume_data.text)
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing structure: {str(e)}")

@app.post("/enhance_resume")
async def enhance_resume_endpoint(
    file: UploadFile,
    target_role: str = "",
    industry: str = "",
    experience_level: str = "",
    key_skills: str = "",
    career_goals: str = "",
    style_preference: str = "Professional"
):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Upload PDF only")
    
    try:
        with pdfplumber.open(file.file) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
        
        if not text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from PDF")
        
        user_inputs = {
            'target_role': target_role,
            'industry': industry,
            'experience_level': experience_level,
            'key_skills': key_skills,
            'career_goals': career_goals,
            'style_preference': style_preference
        }
        
        enhancement = enhance_resume_with_gemini(text, user_inputs)
        return enhancement
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error enhancing resume: {str(e)}")

@app.post("/download_resume_pdf")
async def download_resume_pdf(resume_data: ResumeText):
    try:
        pdf_data = generate_resume_pdf(resume_data.text)
        
        return Response(
            content=pdf_data,
            media_type="application/pdf",
            headers={"Content-Disposition": "attachment; filename=enhanced_resume.pdf"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating PDF: {str(e)}")

@app.get("/list_models")
async def list_models():
    try:
        import google.generativeai as genai
        import os
        from dotenv import load_dotenv
        
        load_dotenv()
        api_key = os.getenv('GEMINI_API_KEY')
        
        if not api_key:
            return {"status": "error", "message": "API key not found"}
        
        genai.configure(api_key=api_key)
        models = list(genai.list_models())
        
        return {
            "status": "success",
            "models": [model.name for model in models]
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/test_gemini")
async def test_gemini():
    try:
        import google.generativeai as genai
        import os
        from dotenv import load_dotenv
        
        load_dotenv()
        api_key = os.getenv('GEMINI_API_KEY')
        
        if not api_key:
            return {"status": "error", "message": "API key not found"}
        
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('models/gemini-2.5-flash')
        
        response = model.generate_content("Say 'Gemini API is working!'")
        
        return {
            "status": "success", 
            "message": "Gemini API is working!",
            "response": response.text
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
