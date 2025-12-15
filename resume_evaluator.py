
import re
from collections import Counter

def evaluate_resume(text):
    keywords = {
        "python": 10, "machine learning": 10, "data analysis": 8,
        "deep learning": 10, "sql": 6, "communication": 5,
        "fastapi": 5, "javascript": 8, "react": 7, "node.js": 7,
        "aws": 8, "docker": 6, "kubernetes": 7, "git": 4,
        "agile": 5, "scrum": 5, "leadership": 6, "teamwork": 4
    }

    score = 0
    improvements = []
    missing = []

    for key, weight in keywords.items():
        if key.lower() in text.lower():
            score += weight
        else:
            missing.append(key)

    if len(text) < 500:
        improvements.append("Add more detailed project descriptions.")
    if "project" not in text.lower():
        improvements.append("Include at least 2–3 projects with measurable results.")
    if not re.search(r'\b\d+%|\b\d+x|\$\d+', text):
        improvements.append("Add quantifiable achievements with numbers/percentages.")
    if "education" not in text.lower():
        improvements.append("Include education section.")

    score = min(100, score)
    return score, improvements, missing

def match_job_description(resume_text, job_data):
    job_title = job_data.get('job_title', '')
    job_desc = job_data.get('description', '')
    required_skills = job_data.get('required_skills', [])
    
    combined_job_text = f"{job_title} {job_desc} {' '.join(required_skills)}".lower()
    resume_lower = resume_text.lower()
    
    # Extract keywords from job description
    job_words = re.findall(r'\b\w{3,}\b', combined_job_text)
    job_keywords = [word for word in set(job_words) if len(word) > 3]
    
    matched_skills = []
    missing_skills = []
    
    for skill in job_keywords[:20]:  # Top 20 keywords
        if skill in resume_lower:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)
    
    match_percentage = (len(matched_skills) / len(job_keywords[:20])) * 100 if job_keywords else 0
    
    return {
        "match_percentage": round(match_percentage, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills[:10],
        "recommendations": [
            f"Add '{skill}' to your resume" for skill in missing_skills[:5]
        ]
    }

def optimize_for_ats(resume_text):
    issues = []
    suggestions = []
    
    # Check for common ATS issues
    if len(re.findall(r'\b[A-Z]{2,}\b', resume_text)) > 10:
        issues.append("Too many acronyms without expansion")
        suggestions.append("Spell out acronyms on first use")
    
    if not re.search(r'\b(skills|technical skills|core competencies)\b', resume_text, re.I):
        issues.append("Missing dedicated skills section")
        suggestions.append("Add a clear 'Skills' or 'Technical Skills' section")
    
    if len(re.findall(r'[^\w\s]', resume_text)) / len(resume_text) > 0.1:
        issues.append("Too many special characters")
        suggestions.append("Reduce special characters and symbols")
    
    return {
        "ats_score": max(0, 100 - len(issues) * 15),
        "issues": issues,
        "suggestions": suggestions,
        "keyword_density": len(re.findall(r'\b\w+\b', resume_text)) / len(resume_text.split())
    }

def get_resume_templates():
    return {
        "software_engineer": {
            "title": "Software Engineer",
            "sections": ["Contact", "Professional Summary", "Technical Skills", "Work Experience", "Projects", "Education"],
            "template": {
                "contact": "[Your Name]\n[Phone] | [Email] | [LinkedIn] | [GitHub]\n[City, State]",
                "summary": "Experienced Software Engineer with [X] years developing scalable web applications and systems. Proficient in [languages] with expertise in [frameworks/technologies]. Strong problem-solving skills and passion for clean, efficient code.",
                "skills": {
                    "Programming Languages": "Python, JavaScript, Java, C++",
                    "Frameworks": "React, Node.js, Django, Spring Boot",
                    "Databases": "PostgreSQL, MongoDB, Redis",
                    "Tools & Technologies": "Docker, Kubernetes, AWS, Git",
                    "Methodologies": "Agile, TDD, CI/CD"
                },
                "experience": "**Software Engineer | [Company] | [Dates]**\n• Developed and maintained [type] applications serving [number] users\n• Implemented [technology/feature] resulting in [quantifiable impact]\n• Collaborated with cross-functional teams to deliver [project/feature]\n• Optimized [system/process] improving performance by [percentage]",
                "projects": "**[Project Name]** | [Technologies Used]\n• Built [description] with [impact/metrics]\n• Implemented [key features] using [technologies]\n• [GitHub/Demo Link]",
                "education": "**[Degree] in [Field]** | [University] | [Year]\nRelevant Coursework: Data Structures, Algorithms, Software Engineering"
            }
        },
        "data_scientist": {
            "title": "Data Scientist",
            "sections": ["Contact", "Professional Summary", "Technical Skills", "Work Experience", "Projects", "Education", "Publications"],
            "template": {
                "contact": "[Your Name]\n[Phone] | [Email] | [LinkedIn] | [Portfolio]\n[City, State]",
                "summary": "Data Scientist with [X] years of experience in machine learning, statistical analysis, and data visualization. Proven track record of extracting actionable insights from complex datasets and building predictive models that drive business decisions.",
                "skills": {
                    "Programming": "Python, R, SQL, Scala",
                    "Machine Learning": "Scikit-learn, TensorFlow, PyTorch, XGBoost",
                    "Data Visualization": "Matplotlib, Seaborn, Plotly, Tableau",
                    "Big Data": "Spark, Hadoop, Kafka",
                    "Cloud Platforms": "AWS, GCP, Azure",
                    "Statistics": "Hypothesis Testing, A/B Testing, Regression Analysis"
                },
                "experience": "**Data Scientist | [Company] | [Dates]**\n• Developed ML models achieving [accuracy/performance metric]\n• Analyzed [data volume] of data to identify [insights/patterns]\n• Built predictive models that increased [business metric] by [percentage]\n• Collaborated with stakeholders to translate business requirements into data solutions",
                "projects": "**[Project Name]** | [Technologies Used]\n• Developed [model type] to predict [outcome] with [accuracy]%\n• Processed and analyzed [data description] using [tools]\n• Delivered insights that led to [business impact]",
                "education": "**[Degree] in [Field]** | [University] | [Year]\nRelevant Coursework: Statistics, Machine Learning, Data Mining"
            }
        },
        "product_manager": {
            "title": "Product Manager",
            "sections": ["Contact", "Professional Summary", "Core Competencies", "Work Experience", "Key Achievements", "Education"],
            "template": {
                "contact": "[Your Name]\n[Phone] | [Email] | [LinkedIn]\n[City, State]",
                "summary": "Strategic Product Manager with [X] years of experience driving product vision and execution. Proven ability to lead cross-functional teams, analyze market trends, and deliver products that exceed user expectations and business goals.",
                "skills": {
                    "Product Strategy": "Roadmap Planning, Market Research, Competitive Analysis",
                    "Analytics": "Google Analytics, Mixpanel, A/B Testing, KPI Tracking",
                    "User Research": "User Interviews, Surveys, Persona Development",
                    "Project Management": "Agile, Scrum, Jira, Confluence",
                    "Technical": "SQL, API Understanding, Wireframing"
                },
                "experience": "**Product Manager | [Company] | [Dates]**\n• Led product development for [product] serving [number] users\n• Increased [metric] by [percentage] through [initiative/feature]\n• Managed product roadmap and prioritized features based on [criteria]\n• Collaborated with engineering, design, and marketing teams",
                "achievements": "• Launched [product/feature] resulting in [business impact]\n• Grew [metric] from [start] to [end] over [timeframe]\n• Led [initiative] that improved [KPI] by [percentage]",
                "education": "**[Degree] in [Field]** | [University] | [Year]\nRelevant Coursework: Business Strategy, Marketing, Economics"
            }
        },
        "marketing_manager": {
            "title": "Marketing Manager",
            "sections": ["Contact", "Professional Summary", "Core Skills", "Work Experience", "Campaigns & Results", "Education"],
            "template": {
                "contact": "[Your Name]\n[Phone] | [Email] | [LinkedIn]\n[City, State]",
                "summary": "Results-driven Marketing Manager with [X] years of experience in digital marketing, brand management, and campaign optimization. Expertise in developing integrated marketing strategies that drive brand awareness and revenue growth.",
                "skills": {
                    "Digital Marketing": "SEO/SEM, Social Media, Email Marketing, Content Marketing",
                    "Analytics": "Google Analytics, Facebook Ads Manager, HubSpot",
                    "Creative": "Adobe Creative Suite, Canva, Video Editing",
                    "Strategy": "Brand Positioning, Market Segmentation, Campaign Planning",
                    "Tools": "Salesforce, Mailchimp, Hootsuite, WordPress"
                },
                "experience": "**Marketing Manager | [Company] | [Dates]**\n• Developed and executed marketing campaigns generating [revenue/leads]\n• Managed [budget] marketing budget across [channels]\n• Increased brand awareness by [percentage] through [strategies]\n• Led team of [number] marketing professionals",
                "campaigns": "**[Campaign Name]** | [Timeframe]\n• Achieved [metric] exceeding target by [percentage]\n• Utilized [channels/tactics] to reach [audience]\n• Generated [ROI/results] with [budget]",
                "education": "**[Degree] in [Field]** | [University] | [Year]\nRelevant Coursework: Marketing Strategy, Consumer Behavior, Digital Marketing"
            }
        },
        "ui_ux_designer": {
            "title": "UI/UX Designer",
            "sections": ["Contact", "Professional Summary", "Design Skills", "Work Experience", "Featured Projects", "Education"],
            "template": {
                "contact": "[Your Name]\n[Phone] | [Email] | [Portfolio] | [LinkedIn]\n[City, State]",
                "summary": "Creative UI/UX Designer with [X] years of experience creating user-centered digital experiences. Passionate about solving complex problems through intuitive design and improving user satisfaction through research-driven solutions.",
                "skills": {
                    "Design Tools": "Figma, Sketch, Adobe XD, Photoshop, Illustrator",
                    "Prototyping": "InVision, Principle, Framer, Marvel",
                    "User Research": "User Testing, Surveys, Personas, Journey Mapping",
                    "Technical": "HTML/CSS, JavaScript basics, Responsive Design",
                    "Methodologies": "Design Thinking, Agile, Human-Centered Design"
                },
                "experience": "**UI/UX Designer | [Company] | [Dates]**\n• Designed user interfaces for [product type] used by [number] users\n• Conducted user research resulting in [improvement] in user satisfaction\n• Created [deliverables] that improved [metric] by [percentage]\n• Collaborated with developers to ensure design implementation",
                "projects": "**[Project Name]** | [Role] | [Year]\n• Redesigned [product/feature] improving [metric] by [percentage]\n• Conducted [research method] with [number] users\n• [Portfolio Link]",
                "education": "**[Degree] in [Field]** | [University] | [Year]\nRelevant Coursework: Interaction Design, Visual Design, Psychology"
            }
        }
    }

def analyze_resume_structure(text):
    sections = []
    common_sections = ['summary', 'experience', 'education', 'skills', 'projects', 'certifications']
    
    for section in common_sections:
        if re.search(f'\b{section}\b', text, re.I):
            sections.append(section)
    
    word_count = len(text.split())
    sentence_count = len(re.findall(r'[.!?]+', text))
    avg_sentence_length = word_count / max(sentence_count, 1)
    
    return {
        "sections_found": sections,
        "missing_sections": [s for s in common_sections if s not in sections],
        "word_count": word_count,
        "readability_score": min(100, max(0, 100 - (avg_sentence_length - 15) * 2)),
        "structure_score": (len(sections) / len(common_sections)) * 100
    }

import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

def enhance_resume_with_gemini(text, user_inputs):
    """Enhance resume using Gemini AI with user preferences"""
    try:
        # Check if API key exists
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key or api_key == 'your_gemini_api_key_here':
            print("Gemini API key not configured properly")
            return enhance_resume_fallback(text, user_inputs)
        
        # Configure Gemini
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('models/gemini-2.5-flash')
        
        # Build enhancement prompt with user inputs
        prompt = f"""
        You are an expert resume writer and career coach. Please enhance the following resume to make it outstanding, unique, and ATS-friendly.
        
        USER PREFERENCES:
        - Target Role: {user_inputs.get('target_role', 'Not specified')}
        - Industry: {user_inputs.get('industry', 'Not specified')}
        - Experience Level: {user_inputs.get('experience_level', 'Not specified')}
        - Key Skills to Highlight: {user_inputs.get('key_skills', 'Not specified')}
        - Career Goals: {user_inputs.get('career_goals', 'Not specified')}
        - Preferred Style: {user_inputs.get('style_preference', 'Professional')}
        
        ORIGINAL RESUME:
        {text}
        
        ENHANCEMENT REQUIREMENTS:
        1. Make it unique and stand out from typical resumes
        2. Use powerful action verbs and quantifiable achievements
        3. Optimize for ATS (Applicant Tracking Systems)
        4. Ensure professional formatting and structure
        5. Include relevant keywords for the target role/industry
        6. Make bullet points impactful with metrics where possible
        7. Enhance the professional summary to be compelling
        8. Ensure all sections are well-organized and complete
        
        Please provide ONLY the enhanced resume content without any explanations or additional text.
        """
        
        # Generate enhanced resume
        response = model.generate_content(prompt)
        enhanced_text = response.text.strip()
        
        # Calculate scores
        original_score, _, _ = evaluate_resume(text)
        new_score, _, _ = evaluate_resume(enhanced_text)
        
        improvements_made = [
            "Enhanced with AI-powered language optimization",
            "Improved action verbs and professional terminology",
            "Optimized for target role and industry",
            "Added compelling professional summary",
            "Structured for ATS compatibility"
        ]
        
        return {
            'original_text': text,
            'enhanced_text': enhanced_text,
            'original_score': original_score,
            'enhanced_score': new_score,
            'improvements_made': improvements_made,
            'score_improvement': new_score - original_score,
            'ai_powered': True
        }
        
    except Exception as e:
        print(f"Gemini API error: {str(e)}")
        # Fallback to basic enhancement if Gemini fails
        return enhance_resume_fallback(text, user_inputs)

def enhance_resume_fallback(text, user_inputs):
    """Fallback enhancement method if Gemini API fails"""
    enhanced_text = text
    
    # Basic enhancements based on user inputs
    if user_inputs.get('target_role'):
        enhanced_text = f"OBJECTIVE: Seeking {user_inputs['target_role']} position\n\n" + enhanced_text
    
    original_score, _, _ = evaluate_resume(text)
    new_score = min(100, original_score + 15)  # Basic improvement
    
    return {
        'original_text': text,
        'enhanced_text': enhanced_text,
        'original_score': original_score,
        'enhanced_score': new_score,
        'improvements_made': ['Basic enhancement applied (Gemini API unavailable)'],
        'score_improvement': new_score - original_score,
        'ai_powered': False
    }

def enhance_summary(line, keywords):
    """Enhance summary/objective section"""
    if len(line.split()) < 10:
        return f"Experienced professional with proven track record in {', '.join(keywords['technical'][:3])}. {line} Demonstrated ability to deliver results and drive innovation."
    
    # Add power words if missing
    enhanced = line
    if not any(word in line.lower() for word in ['experienced', 'proven', 'skilled']):
        enhanced = f"Experienced {enhanced}"
    
    return enhanced

def enhance_experience(line, keywords):
    """Enhance experience/project bullet points"""
    if line.startswith('•') or line.startswith('-'):
        # Check if it has metrics
        if not re.search(r'\d+[%$]|\d+[kK]|\d+x', line):
            # Add sample metrics
            metrics = keywords['metrics']
            line += f" and {metrics[hash(line) % len(metrics)]}"
        
        # Ensure it starts with action verb
        if not any(verb.lower() in line.lower() for verb in keywords['action_verbs']):
            action_verb = keywords['action_verbs'][hash(line) % len(keywords['action_verbs'])]
            line = line.replace('•', f"• {action_verb}", 1).replace('- ', f"• {action_verb} ", 1)
    
    return line

def enhance_skills(line, keywords):
    """Enhance skills section"""
    # Add missing technical skills
    existing_skills = line.lower()
    missing_skills = [skill for skill in keywords['technical'] if skill.lower() not in existing_skills]
    
    if missing_skills and ':' in line:
        line += f", {', '.join(missing_skills[:3])}"
    
    return line

def get_missing_sections(text):
    """Identify missing resume sections"""
    required_sections = ['summary', 'experience', 'skills', 'education']
    missing = []
    
    for section in required_sections:
        if not re.search(f'\b{section}\b', text, re.I):
            missing.append(section)
    
    return missing

def get_section_template(section):
    """Get template content for missing sections"""
    templates = {
        'summary': 'Experienced professional with strong background in technology and proven track record of delivering results. Skilled in multiple programming languages and frameworks with excellent problem-solving abilities.',
        'experience': '• Developed and maintained applications serving thousands of users\n• Implemented new features resulting in 25% performance improvement\n• Collaborated with cross-functional teams to deliver projects on time',
        'skills': 'Technical Skills: Python, JavaScript, SQL, Git, AWS\nSoft Skills: Leadership, Communication, Problem-solving, Teamwork',
        'education': 'Bachelor of Science in Computer Science\nRelevant Coursework: Data Structures, Algorithms, Software Engineering'
    }
    
    return templates.get(section, f'[Add your {section} information here]')
