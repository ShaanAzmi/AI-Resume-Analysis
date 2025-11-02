"""
Resume Parser Module
Uses NLP and pattern matching to extract information from resumes
"""

import re
import spacy
from pdfminer.high_level import extract_text
from pdfminer.pdfpage import PDFPage
import io


class ResumeAnalyzer:
    """Main class for analyzing resumes using NLP"""
    
    def __init__(self, resume_path):
        """Initialize the analyzer with a resume file path"""
        self.resume_path = resume_path
        self.raw_text = self._extract_text_from_pdf()
        
        # Load spaCy model for NLP
        try:
            self.nlp = spacy.load('en_core_web_sm')
        except:
            print("Downloading spaCy model...")
            import subprocess
            subprocess.run(['python', '-m', 'spacy', 'download', 'en_core_web_sm'])
            self.nlp = spacy.load('en_core_web_sm')
        
        self.doc = self.nlp(self.raw_text)
    
    def _extract_text_from_pdf(self):
        """Extract text from PDF file"""
        try:
            text = extract_text(self.resume_path)
            return text
        except Exception as e:
            print(f"Error extracting text: {e}")
            return ""
    
    def _get_page_count(self):
        """Get number of pages in PDF"""
        try:
            with open(self.resume_path, 'rb') as file:
                pages = list(PDFPage.get_pages(file))
                return len(pages)
        except:
            return 1
    
    def extract_name(self):
        """Extract name using NER (Named Entity Recognition)"""
        for ent in self.doc.ents:
            if ent.label_ == 'PERSON':
                return ent.text
        
        # Fallback: get first line
        lines = self.raw_text.split('\n')
        for line in lines[:5]:
            if len(line.strip()) > 0 and len(line.strip()) < 50:
                return line.strip()
        
        return "Not Found"
    
    def extract_email(self):
        """Extract email using regex"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, self.raw_text)
        return emails[0] if emails else None
    
    def extract_phone(self):
        """Extract phone number using regex"""
        phone_patterns = [
            r'\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'\d{10}'
        ]
        
        for pattern in phone_patterns:
            phones = re.findall(pattern, self.raw_text)
            if phones:
                return phones[0]
        
        return None
    
    def extract_skills(self):
        """Extract skills using predefined skill database"""
        # Comprehensive skill list
        skill_database = {
            'programming': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 'kotlin', 
                          'go', 'rust', 'typescript', 'scala', 'r', 'matlab', 'sql', 'html', 'css'],
            'frameworks': ['react', 'angular', 'vue', 'django', 'flask', 'spring', 'node.js', 'express',
                         'fastapi', 'laravel', 'rails', 'asp.net', 'tensorflow', 'pytorch', 'keras',
                         'scikit-learn', 'pandas', 'numpy', 'opencv'],
            'databases': ['mysql', 'postgresql', 'mongodb', 'redis', 'oracle', 'sql server', 'sqlite',
                        'cassandra', 'dynamodb', 'firebase'],
            'cloud': ['aws', 'azure', 'gcp', 'google cloud', 'heroku', 'docker', 'kubernetes', 'jenkins'],
            'tools': ['git', 'github', 'gitlab', 'jira', 'confluence', 'slack', 'trello', 'figma',
                     'adobe xd', 'photoshop', 'illustrator', 'sketch'],
            'mobile': ['android', 'ios', 'react native', 'flutter', 'xamarin', 'ionic'],
            'data_science': ['machine learning', 'deep learning', 'nlp', 'computer vision', 'data analysis',
                           'data visualization', 'statistics', 'tableau', 'power bi', 'excel'],
            'soft_skills': ['leadership', 'communication', 'teamwork', 'problem solving', 'critical thinking',
                          'time management', 'project management', 'agile', 'scrum']
        }
        
        found_skills = []
        text_lower = self.raw_text.lower()
        
        for category, skills in skill_database.items():
            for skill in skills:
                if skill.lower() in text_lower:
                    if skill not in found_skills:
                        found_skills.append(skill)
        
        return found_skills
    
    def extract_education(self):
        """Extract education information"""
        education_keywords = ['bachelor', 'master', 'phd', 'b.tech', 'm.tech', 'bsc', 'msc', 
                            'bca', 'mca', 'mba', 'be', 'me', 'b.e', 'm.e']
        
        education = []
        lines = self.raw_text.split('\n')
        
        for i, line in enumerate(lines):
            line_lower = line.lower()
            for keyword in education_keywords:
                if keyword in line_lower:
                    education.append(line.strip())
                    break
        
        return education[:3]  # Return top 3
    
    def extract_experience_level(self):
        """Determine experience level based on keywords and content"""
        text_upper = self.raw_text.upper()
        
        # Check for experience indicators
        if any(keyword in text_upper for keyword in ['EXPERIENCE', 'WORK EXPERIENCE', 'PROFESSIONAL EXPERIENCE']):
            # Count years of experience
            year_pattern = r'(\d+)\+?\s*(?:years?|yrs?)'
            years = re.findall(year_pattern, self.raw_text, re.IGNORECASE)
            
            if years:
                max_years = max([int(y) for y in years])
                if max_years >= 5:
                    return 'Senior'
                elif max_years >= 2:
                    return 'Experienced'
                else:
                    return 'Intermediate'
            
            return 'Experienced'
        
        elif any(keyword in text_upper for keyword in ['INTERNSHIP', 'INTERN']):
            return 'Intermediate'
        
        else:
            return 'Fresher'
    
    def extract_certifications(self):
        """Extract certifications"""
        cert_keywords = ['certified', 'certification', 'certificate', 'credential']
        certifications = []
        
        lines = self.raw_text.split('\n')
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in cert_keywords):
                if len(line.strip()) > 10 and len(line.strip()) < 100:
                    certifications.append(line.strip())
        
        return certifications[:5]
    
    def extract_all_data(self):
        """Extract all information from resume"""
        return {
            'name': self.extract_name(),
            'email': self.extract_email(),
            'phone': self.extract_phone(),
            'skills': self.extract_skills(),
            'education': self.extract_education(),
            'experience_level': self.extract_experience_level(),
            'certifications': self.extract_certifications(),
            'page_count': self._get_page_count(),
            'raw_text': self.raw_text
        }

