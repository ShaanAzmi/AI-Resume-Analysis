"""
SmartCV Analyzer - AI-Powered Resume Intelligence System
A modern Flask-based resume analysis tool with advanced NLP capabilities
"""

from flask import Flask, render_template, request, jsonify, session, send_file
from werkzeug.utils import secure_filename
import os
import secrets
from datetime import datetime
import json

# Import custom modules
from modules.resume_parser import ResumeAnalyzer
from modules.database import DatabaseManager
from modules.recommendations import RecommendationEngine
from modules.scoring import ResumeScorer

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'pdf'}

# Initialize components
db_manager = DatabaseManager()
recommendation_engine = RecommendationEngine()
resume_scorer = ResumeScorer()

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze_resume():
    """Analyze uploaded resume"""
    try:
        # Check if file is present
        if 'resume' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['resume']
        user_name = request.form.get('name', 'Anonymous')
        user_email = request.form.get('email', '')
        user_phone = request.form.get('phone', '')
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Initialize analyzer
        analyzer = ResumeAnalyzer(filepath)
        
        # Extract data
        extracted_data = analyzer.extract_all_data()
        
        # Get recommendations
        recommendations = recommendation_engine.get_recommendations(extracted_data)
        
        # Calculate scores
        scores = resume_scorer.calculate_scores(extracted_data, filepath)
        
        # Prepare response
        analysis_result = {
            'personal_info': {
                'name': extracted_data.get('name', user_name),
                'email': extracted_data.get('email', user_email),
                'phone': extracted_data.get('phone', user_phone),
                'degree': extracted_data.get('degree', 'Not specified')
            },
            'extracted_data': {
                'skills': extracted_data.get('skills', []),
                'experience_level': extracted_data.get('experience_level', 'Fresher'),
                'total_experience': extracted_data.get('total_experience', 0),
                'education': extracted_data.get('education', []),
                'certifications': extracted_data.get('certifications', []),
                'page_count': extracted_data.get('page_count', 1)
            },
            'predictions': {
                'predicted_role': recommendations.get('predicted_role', 'General'),
                'confidence': recommendations.get('confidence', 0),
                'suitable_industries': recommendations.get('industries', [])
            },
            'recommendations': {
                'skills_to_add': recommendations.get('skills_to_add', []),
                'courses': recommendations.get('courses', []),
                'improvements': recommendations.get('improvements', [])
            },
            'scores': {
                'overall_score': scores.get('overall_score', 0),
                'ats_score': scores.get('ats_score', 0),
                'completeness_score': scores.get('completeness_score', 0),
                'keyword_density': scores.get('keyword_density', 0),
                'breakdown': scores.get('breakdown', {})
            },
            'analysis_id': timestamp
        }
        
        # Save to database
        db_manager.save_analysis(
            user_name=user_name,
            user_email=user_email,
            user_phone=user_phone,
            filename=unique_filename,
            analysis_data=analysis_result
        )
        
        return jsonify(analysis_result)
    
    except Exception as e:
        print(f"Error analyzing resume: {str(e)}")
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500


@app.route('/admin')
def admin_dashboard():
    """Admin dashboard"""
    return render_template('admin.html')


@app.route('/admin/login', methods=['POST'])
def admin_login():
    """Admin login"""
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    # Simple authentication (in production, use proper auth)
    if username == 'admin' and password == 'smartcv2024':
        session['admin_logged_in'] = True
        return jsonify({'success': True})
    
    return jsonify({'success': False, 'error': 'Invalid credentials'}), 401


@app.route('/admin/stats')
def admin_stats():
    """Get admin statistics"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    stats = db_manager.get_statistics()
    return jsonify(stats)


@app.route('/admin/data')
def admin_data():
    """Get all analysis data"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = db_manager.get_all_analyses()
    return jsonify(data)


@app.route('/feedback', methods=['POST'])
def submit_feedback():
    """Submit user feedback"""
    data = request.get_json()
    db_manager.save_feedback(
        name=data.get('name'),
        email=data.get('email'),
        rating=data.get('rating'),
        comment=data.get('comment')
    )
    return jsonify({'success': True})


@app.route('/export/<analysis_id>')
def export_report(analysis_id):
    """Export analysis report as PDF"""
    # This would generate a PDF report
    # For now, return JSON
    return jsonify({'message': 'Export feature coming soon'})


if __name__ == '__main__':
    # Initialize database
    db_manager.initialize_database()
    
    # Run app
    app.run(debug=True, host='0.0.0.0', port=5000)

