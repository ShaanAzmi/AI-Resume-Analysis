"""
Resume Scoring Module
Calculates various scores for resume quality assessment
"""

import re


class ResumeScorer:
    """Calculate resume scores and ATS compatibility"""
    
    def __init__(self):
        """Initialize scorer with scoring criteria"""
        self.ats_keywords = [
            'experience', 'education', 'skills', 'projects', 'achievements',
            'certifications', 'objective', 'summary', 'work', 'professional'
        ]
    
    def calculate_ats_score(self, raw_text):
        """
        Calculate ATS (Applicant Tracking System) compatibility score
        ATS systems scan for specific keywords and formatting
        """
        score = 0
        max_score = 100
        text_upper = raw_text.upper()
        
        # Check for essential sections (40 points)
        section_keywords = {
            'EXPERIENCE': 10,
            'EDUCATION': 10,
            'SKILLS': 10,
            'PROJECTS': 5,
            'SUMMARY': 5
        }
        
        for keyword, points in section_keywords.items():
            if keyword in text_upper:
                score += points
        
        # Check for contact information (20 points)
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        phone_pattern = r'\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        
        if re.search(email_pattern, raw_text):
            score += 10
        if re.search(phone_pattern, raw_text):
            score += 10
        
        # Check for action verbs (20 points)
        action_verbs = ['developed', 'managed', 'created', 'implemented', 'designed',
                       'led', 'achieved', 'improved', 'increased', 'reduced']
        
        found_verbs = sum(1 for verb in action_verbs if verb in raw_text.lower())
        score += min(found_verbs * 2, 20)
        
        # Check for quantifiable achievements (20 points)
        # Look for numbers/percentages
        numbers = re.findall(r'\d+%|\d+\+', raw_text)
        if len(numbers) >= 5:
            score += 20
        elif len(numbers) >= 3:
            score += 15
        elif len(numbers) >= 1:
            score += 10
        
        return min(score, max_score)
    
    def calculate_completeness_score(self, extracted_data):
        """
        Calculate completeness score based on extracted information
        """
        score = 0
        max_score = 100
        
        # Personal information (20 points)
        if extracted_data.get('name'):
            score += 7
        if extracted_data.get('email'):
            score += 7
        if extracted_data.get('phone'):
            score += 6
        
        # Skills (25 points)
        skills_count = len(extracted_data.get('skills', []))
        if skills_count >= 10:
            score += 25
        elif skills_count >= 7:
            score += 20
        elif skills_count >= 5:
            score += 15
        elif skills_count >= 3:
            score += 10
        elif skills_count >= 1:
            score += 5
        
        # Education (20 points)
        education_count = len(extracted_data.get('education', []))
        if education_count >= 2:
            score += 20
        elif education_count >= 1:
            score += 15
        
        # Experience level (15 points)
        exp_level = extracted_data.get('experience_level', 'Fresher')
        if exp_level == 'Senior':
            score += 15
        elif exp_level == 'Experienced':
            score += 12
        elif exp_level == 'Intermediate':
            score += 10
        else:
            score += 7
        
        # Certifications (10 points)
        cert_count = len(extracted_data.get('certifications', []))
        if cert_count >= 3:
            score += 10
        elif cert_count >= 2:
            score += 7
        elif cert_count >= 1:
            score += 5
        
        # Page count (10 points)
        page_count = extracted_data.get('page_count', 1)
        if page_count == 1 or page_count == 2:
            score += 10
        elif page_count == 3:
            score += 5
        
        return min(score, max_score)
    
    def calculate_keyword_density(self, raw_text, skills):
        """
        Calculate keyword density - how well skills are distributed
        """
        if not skills:
            return 0
        
        text_lower = raw_text.lower()
        total_words = len(raw_text.split())
        
        if total_words == 0:
            return 0
        
        # Count skill mentions
        skill_mentions = 0
        for skill in skills:
            skill_mentions += text_lower.count(skill.lower())
        
        # Calculate density (percentage)
        density = (skill_mentions / total_words) * 100
        
        # Ideal density is 2-5%
        if 2 <= density <= 5:
            score = 100
        elif 1 <= density < 2:
            score = 70
        elif 5 < density <= 7:
            score = 80
        elif density < 1:
            score = 40
        else:
            score = 50  # Too high density might look like keyword stuffing
        
        return round(score, 2)
    
    def calculate_overall_score(self, ats_score, completeness_score, keyword_density):
        """
        Calculate overall resume score
        Weighted average of different scores
        """
        # Weights
        ats_weight = 0.4
        completeness_weight = 0.4
        keyword_weight = 0.2
        
        overall = (ats_score * ats_weight + 
                  completeness_score * completeness_weight + 
                  keyword_density * keyword_weight)
        
        return round(overall, 2)
    
    def get_score_breakdown(self, ats_score, completeness_score, keyword_density):
        """Get detailed breakdown of scores"""
        breakdown = {
            'ats': {
                'score': ats_score,
                'grade': self._get_grade(ats_score),
                'description': 'ATS Compatibility - How well your resume works with automated systems'
            },
            'completeness': {
                'score': completeness_score,
                'grade': self._get_grade(completeness_score),
                'description': 'Completeness - How complete and detailed your resume is'
            },
            'keyword_density': {
                'score': keyword_density,
                'grade': self._get_grade(keyword_density),
                'description': 'Keyword Optimization - How well your skills are represented'
            }
        }
        
        return breakdown
    
    def _get_grade(self, score):
        """Convert score to letter grade"""
        if score >= 90:
            return 'A+'
        elif score >= 80:
            return 'A'
        elif score >= 70:
            return 'B'
        elif score >= 60:
            return 'C'
        elif score >= 50:
            return 'D'
        else:
            return 'F'
    
    def calculate_scores(self, extracted_data, resume_path):
        """Calculate all scores"""
        raw_text = extracted_data.get('raw_text', '')
        skills = extracted_data.get('skills', [])
        
        # Calculate individual scores
        ats_score = self.calculate_ats_score(raw_text)
        completeness_score = self.calculate_completeness_score(extracted_data)
        keyword_density = self.calculate_keyword_density(raw_text, skills)
        
        # Calculate overall score
        overall_score = self.calculate_overall_score(
            ats_score, completeness_score, keyword_density
        )
        
        # Get breakdown
        breakdown = self.get_score_breakdown(
            ats_score, completeness_score, keyword_density
        )
        
        return {
            'overall_score': overall_score,
            'ats_score': ats_score,
            'completeness_score': completeness_score,
            'keyword_density': keyword_density,
            'breakdown': breakdown,
            'grade': self._get_grade(overall_score)
        }

