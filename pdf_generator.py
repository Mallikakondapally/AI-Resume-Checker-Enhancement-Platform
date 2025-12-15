from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
import io
import re

def generate_resume_pdf(resume_text, filename="enhanced_resume.pdf"):
    """Generate a structured PDF from resume text"""
    
    # Create a BytesIO buffer
    buffer = io.BytesIO()
    
    # Create the PDF document
    doc = SimpleDocTemplate(buffer, pagesize=letter, 
                          rightMargin=72, leftMargin=72, 
                          topMargin=72, bottomMargin=18)
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=12,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#2c3e50')
    )
    
    section_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=6,
        spaceBefore=12,
        textColor=colors.HexColor('#34495e'),
        borderWidth=1,
        borderColor=colors.HexColor('#3498db'),
        borderPadding=5,
        backColor=colors.HexColor('#ecf0f1')
    )
    
    content_style = ParagraphStyle(
        'Content',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6,
        alignment=TA_JUSTIFY,
        leftIndent=12
    )
    
    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=3,
        leftIndent=24,
        bulletIndent=12
    )
    
    # Parse resume content
    story = []
    lines = resume_text.split('\n')
    
    # Extract name from first line or use default
    name = lines[0].strip() if lines else "Professional Resume"
    if not re.match(r'^[A-Za-z\s]+$', name) or len(name) > 50:
        name = "Professional Resume"
    
    # Add title
    story.append(Paragraph(name, title_style))
    story.append(Spacer(1, 12))
    
    current_section = None
    section_content = []
    
    for line in lines[1:]:  # Skip the first line (name)
        line = line.strip()
        
        if not line:
            continue
            
        # Check if line is a section header
        if is_section_header(line):
            # Add previous section if exists
            if current_section and section_content:
                add_section_to_story(story, current_section, section_content, section_style, content_style, bullet_style)
                section_content = []
            
            current_section = line
        else:
            section_content.append(line)
    
    # Add the last section
    if current_section and section_content:
        add_section_to_story(story, current_section, section_content, section_style, content_style, bullet_style)
    
    # Build PDF
    doc.build(story)
    
    # Get the value of the BytesIO buffer
    pdf_data = buffer.getvalue()
    buffer.close()
    
    return pdf_data

def is_section_header(line):
    """Check if a line is a section header"""
    section_keywords = [
        'summary', 'objective', 'experience', 'education', 'skills', 
        'projects', 'certifications', 'achievements', 'contact',
        'technical skills', 'work experience', 'professional experience',
        'core competencies', 'key achievements', 'professional summary'
    ]
    
    line_lower = line.lower()
    
    # Check if line is all caps or contains section keywords
    if line.isupper() and len(line) > 3:
        return True
    
    for keyword in section_keywords:
        if keyword in line_lower:
            return True
    
    return False

def add_section_to_story(story, section_title, content, section_style, content_style, bullet_style):
    """Add a section to the PDF story"""
    
    # Add section header
    story.append(Paragraph(section_title.upper(), section_style))
    
    # Process content
    for line in content:
        if line.startswith('•') or line.startswith('-') or line.startswith('*'):
            # Bullet point
            clean_line = line[1:].strip()
            story.append(Paragraph(f"• {clean_line}", bullet_style))
        elif ':' in line and len(line.split(':')) == 2:
            # Key-value pair (like skills)
            key, value = line.split(':', 1)
            formatted_line = f"<b>{key.strip()}:</b> {value.strip()}"
            story.append(Paragraph(formatted_line, content_style))
        else:
            # Regular content
            story.append(Paragraph(line, content_style))
    
    story.append(Spacer(1, 6))

def create_contact_section(contact_info):
    """Create a formatted contact section"""
    if not contact_info:
        return []
    
    # Parse contact information
    lines = contact_info.split('\n')
    contact_data = []
    
    for line in lines:
        if line.strip():
            contact_data.append([line.strip()])
    
    if contact_data:
        contact_table = Table(contact_data, colWidths=[6*inch])
        contact_table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        return [contact_table, Spacer(1, 12)]
    
    return []