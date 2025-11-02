"""
Recommendation Engine Module
Provides intelligent recommendations based on resume analysis
"""

import random


class RecommendationEngine:
    """Engine for generating personalized recommendations"""
    
    def __init__(self):
        """Initialize recommendation engine with knowledge base"""
        self.role_keywords = {
            'Data Scientist': {
                'keywords': ['python', 'machine learning', 'deep learning', 'tensorflow', 'pytorch', 
                           'keras', 'pandas', 'numpy', 'scikit-learn', 'statistics', 'data analysis'],
                'skills_to_add': ['Data Visualization', 'Statistical Modeling', 'A/B Testing', 
                                'Feature Engineering', 'Model Deployment', 'Big Data', 'Spark', 'Hadoop'],
                'courses': [
                    {'name': 'Machine Learning Specialization', 'provider': 'Coursera', 
                     'url': 'https://www.coursera.org/specializations/machine-learning-introduction'},
                    {'name': 'Deep Learning Specialization', 'provider': 'Coursera',
                     'url': 'https://www.coursera.org/specializations/deep-learning'},
                    {'name': 'Data Science Professional Certificate', 'provider': 'IBM',
                     'url': 'https://www.coursera.org/professional-certificates/ibm-data-science'}
                ]
            },
            'Full Stack Developer': {
                'keywords': ['react', 'angular', 'vue', 'node.js', 'django', 'flask', 'javascript',
                           'html', 'css', 'mongodb', 'sql', 'express', 'rest api'],
                'skills_to_add': ['GraphQL', 'Docker', 'CI/CD', 'Microservices', 'Redis', 
                                'WebSockets', 'OAuth', 'JWT', 'Testing (Jest/Mocha)'],
                'courses': [
                    {'name': 'Full Stack Web Development', 'provider': 'Udemy',
                     'url': 'https://www.udemy.com/course/the-complete-web-development-bootcamp/'},
                    {'name': 'React - The Complete Guide', 'provider': 'Udemy',
                     'url': 'https://www.udemy.com/course/react-the-complete-guide/'},
                    {'name': 'Node.js Developer Course', 'provider': 'Udemy',
                     'url': 'https://www.udemy.com/course/the-complete-nodejs-developer-course-2/'}
                ]
            },
            'Mobile App Developer': {
                'keywords': ['android', 'ios', 'flutter', 'react native', 'swift', 'kotlin', 
                           'java', 'mobile', 'xamarin'],
                'skills_to_add': ['Firebase', 'Push Notifications', 'App Store Optimization', 
                                'Mobile UI/UX', 'SQLite', 'Core Data', 'Material Design'],
                'courses': [
                    {'name': 'Flutter & Dart Complete Guide', 'provider': 'Udemy',
                     'url': 'https://www.udemy.com/course/learn-flutter-dart-to-build-ios-android-apps/'},
                    {'name': 'iOS App Development', 'provider': 'Udacity',
                     'url': 'https://www.udacity.com/course/ios-developer-nanodegree--nd003'},
                    {'name': 'Android Kotlin Developer', 'provider': 'Google',
                     'url': 'https://developer.android.com/courses'}
                ]
            },
            'DevOps Engineer': {
                'keywords': ['docker', 'kubernetes', 'jenkins', 'aws', 'azure', 'gcp', 'ci/cd',
                           'terraform', 'ansible', 'linux', 'bash'],
                'skills_to_add': ['Infrastructure as Code', 'Monitoring (Prometheus/Grafana)', 
                                'GitOps', 'Service Mesh', 'Container Orchestration', 'Cloud Security'],
                'courses': [
                    {'name': 'DevOps Engineering Course', 'provider': 'Udemy',
                     'url': 'https://www.udemy.com/course/devops-engineering-course/'},
                    {'name': 'AWS Certified Solutions Architect', 'provider': 'AWS',
                     'url': 'https://aws.amazon.com/certification/'},
                    {'name': 'Kubernetes for Developers', 'provider': 'Linux Foundation',
                     'url': 'https://training.linuxfoundation.org/training/kubernetes-for-developers/'}
                ]
            },
            'UI/UX Designer': {
                'keywords': ['figma', 'adobe xd', 'sketch', 'photoshop', 'illustrator', 'ui', 'ux',
                           'wireframe', 'prototype', 'user research', 'design thinking'],
                'skills_to_add': ['User Testing', 'Information Architecture', 'Interaction Design',
                                'Design Systems', 'Accessibility', 'Motion Design', 'Usability Testing'],
                'courses': [
                    {'name': 'Google UX Design Certificate', 'provider': 'Google',
                     'url': 'https://www.coursera.org/professional-certificates/google-ux-design'},
                    {'name': 'UI/UX Design Specialization', 'provider': 'Coursera',
                     'url': 'https://www.coursera.org/specializations/ui-ux-design'},
                    {'name': 'Complete Web & Mobile Designer', 'provider': 'Udemy',
                     'url': 'https://www.udemy.com/course/complete-web-designer-mobile-designer-zero-to-mastery/'}
                ]
            },
            'Cloud Architect': {
                'keywords': ['aws', 'azure', 'gcp', 'cloud', 'serverless', 'lambda', 'ec2', 's3'],
                'skills_to_add': ['Multi-Cloud Strategy', 'Cloud Security', 'Cost Optimization',
                                'High Availability', 'Disaster Recovery', 'Cloud Migration'],
                'courses': [
                    {'name': 'AWS Solutions Architect', 'provider': 'AWS',
                     'url': 'https://aws.amazon.com/certification/certified-solutions-architect-associate/'},
                    {'name': 'Azure Solutions Architect', 'provider': 'Microsoft',
                     'url': 'https://learn.microsoft.com/en-us/certifications/azure-solutions-architect/'},
                    {'name': 'Google Cloud Architect', 'provider': 'Google',
                     'url': 'https://cloud.google.com/certification/cloud-architect'}
                ]
            }
        }
    
    def predict_role(self, skills):
        """Predict job role based on skills"""
        if not skills:
            return 'General', 0, []
        
        role_scores = {}
        skills_lower = [s.lower() for s in skills]
        
        for role, data in self.role_keywords.items():
            score = 0
            for keyword in data['keywords']:
                if keyword.lower() in skills_lower:
                    score += 1
            
            if score > 0:
                role_scores[role] = score
        
        if not role_scores:
            return 'General', 0, []
        
        # Get top role
        top_role = max(role_scores, key=role_scores.get)
        max_score = role_scores[top_role]
        total_keywords = len(self.role_keywords[top_role]['keywords'])
        confidence = (max_score / total_keywords) * 100
        
        # Get top 3 roles
        sorted_roles = sorted(role_scores.items(), key=lambda x: x[1], reverse=True)
        top_roles = [role for role, _ in sorted_roles[:3]]
        
        return top_role, round(confidence, 2), top_roles
    
    def get_skill_recommendations(self, predicted_role, current_skills):
        """Get skill recommendations based on predicted role"""
        if predicted_role not in self.role_keywords:
            return []
        
        recommended = self.role_keywords[predicted_role]['skills_to_add']
        current_skills_lower = [s.lower() for s in current_skills]
        
        # Filter out skills already present
        new_skills = [skill for skill in recommended 
                     if skill.lower() not in current_skills_lower]
        
        return new_skills[:8]  # Return top 8
    
    def get_course_recommendations(self, predicted_role):
        """Get course recommendations based on predicted role"""
        if predicted_role not in self.role_keywords:
            return []
        
        courses = self.role_keywords[predicted_role]['courses']
        return courses
    
    def get_improvement_tips(self, extracted_data):
        """Get resume improvement tips"""
        tips = []
        raw_text = extracted_data.get('raw_text', '').upper()
        
        # Check for key sections
        if 'OBJECTIVE' not in raw_text and 'SUMMARY' not in raw_text:
            tips.append({
                'type': 'missing',
                'section': 'Professional Summary',
                'tip': 'Add a compelling professional summary at the top of your resume to grab attention'
            })
        
        if 'PROJECT' not in raw_text:
            tips.append({
                'type': 'missing',
                'section': 'Projects',
                'tip': 'Include relevant projects to showcase your practical skills and experience'
            })
        
        if 'ACHIEVEMENT' not in raw_text and 'AWARD' not in raw_text:
            tips.append({
                'type': 'missing',
                'section': 'Achievements',
                'tip': 'Highlight your achievements and awards to stand out from other candidates'
            })
        
        # Check skills count
        skills_count = len(extracted_data.get('skills', []))
        if skills_count < 5:
            tips.append({
                'type': 'improvement',
                'section': 'Skills',
                'tip': f'You have only {skills_count} skills listed. Add more relevant technical and soft skills'
            })
        
        # Check page count
        page_count = extracted_data.get('page_count', 1)
        if page_count > 2:
            tips.append({
                'type': 'warning',
                'section': 'Length',
                'tip': 'Your resume is too long. Try to keep it within 1-2 pages for better readability'
            })
        
        # Check for contact info
        if not extracted_data.get('email'):
            tips.append({
                'type': 'critical',
                'section': 'Contact',
                'tip': 'Email address is missing. Make sure to include your contact information'
            })
        
        if not extracted_data.get('phone'):
            tips.append({
                'type': 'warning',
                'section': 'Contact',
                'tip': 'Phone number not found. Consider adding it for better reachability'
            })
        
        return tips
    
    def get_recommendations(self, extracted_data):
        """Get all recommendations"""
        skills = extracted_data.get('skills', [])
        
        # Predict role
        predicted_role, confidence, industries = self.predict_role(skills)
        
        # Get recommendations
        skills_to_add = self.get_skill_recommendations(predicted_role, skills)
        courses = self.get_course_recommendations(predicted_role)
        improvements = self.get_improvement_tips(extracted_data)
        
        return {
            'predicted_role': predicted_role,
            'confidence': confidence,
            'industries': industries,
            'skills_to_add': skills_to_add,
            'courses': courses,
            'improvements': improvements
        }

