"""
Database Manager Module
Handles all database operations using SQLite
"""

import sqlite3
import json
from datetime import datetime
import os


class DatabaseManager:
    """Manage database operations"""
    
    def __init__(self, db_path='data/smartcv.db'):
        """Initialize database manager"""
        self.db_path = db_path
        
        # Ensure data directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def initialize_database(self):
        """Create database tables if they don't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create analyses table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_name TEXT NOT NULL,
                user_email TEXT,
                user_phone TEXT,
                filename TEXT NOT NULL,
                predicted_role TEXT,
                experience_level TEXT,
                overall_score REAL,
                ats_score REAL,
                skills_count INTEGER,
                analysis_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create feedback table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT,
                rating INTEGER NOT NULL,
                comment TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_analysis(self, user_name, user_email, user_phone, filename, analysis_data):
        """Save analysis results to database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Extract key metrics
        predicted_role = analysis_data.get('predictions', {}).get('predicted_role', 'Unknown')
        experience_level = analysis_data.get('extracted_data', {}).get('experience_level', 'Unknown')
        overall_score = analysis_data.get('scores', {}).get('overall_score', 0)
        ats_score = analysis_data.get('scores', {}).get('ats_score', 0)
        skills_count = len(analysis_data.get('extracted_data', {}).get('skills', []))
        
        cursor.execute('''
            INSERT INTO analyses 
            (user_name, user_email, user_phone, filename, predicted_role, 
             experience_level, overall_score, ats_score, skills_count, analysis_data)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            user_name, user_email, user_phone, filename, predicted_role,
            experience_level, overall_score, ats_score, skills_count,
            json.dumps(analysis_data)
        ))
        
        conn.commit()
        conn.close()
    
    def save_feedback(self, name, email, rating, comment):
        """Save user feedback"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO feedback (name, email, rating, comment)
            VALUES (?, ?, ?, ?)
        ''', (name, email, rating, comment))
        
        conn.commit()
        conn.close()
    
    def get_statistics(self):
        """Get statistics for admin dashboard"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Total analyses
        cursor.execute('SELECT COUNT(*) as count FROM analyses')
        total_analyses = cursor.fetchone()['count']
        
        # Average scores
        cursor.execute('''
            SELECT 
                AVG(overall_score) as avg_overall,
                AVG(ats_score) as avg_ats
            FROM analyses
        ''')
        avg_scores = cursor.fetchone()
        
        # Role distribution
        cursor.execute('''
            SELECT predicted_role, COUNT(*) as count
            FROM analyses
            GROUP BY predicted_role
            ORDER BY count DESC
        ''')
        role_distribution = [dict(row) for row in cursor.fetchall()]
        
        # Experience level distribution
        cursor.execute('''
            SELECT experience_level, COUNT(*) as count
            FROM analyses
            GROUP BY experience_level
            ORDER BY count DESC
        ''')
        experience_distribution = [dict(row) for row in cursor.fetchall()]
        
        # Recent analyses
        cursor.execute('''
            SELECT user_name, predicted_role, overall_score, created_at
            FROM analyses
            ORDER BY created_at DESC
            LIMIT 10
        ''')
        recent_analyses = [dict(row) for row in cursor.fetchall()]
        
        # Feedback stats
        cursor.execute('''
            SELECT 
                COUNT(*) as total_feedback,
                AVG(rating) as avg_rating
            FROM feedback
        ''')
        feedback_stats = cursor.fetchone()
        
        # Rating distribution
        cursor.execute('''
            SELECT rating, COUNT(*) as count
            FROM feedback
            GROUP BY rating
            ORDER BY rating DESC
        ''')
        rating_distribution = [dict(row) for row in cursor.fetchall()]
        
        conn.close()
        
        return {
            'total_analyses': total_analyses,
            'avg_overall_score': round(avg_scores['avg_overall'] or 0, 2),
            'avg_ats_score': round(avg_scores['avg_ats'] or 0, 2),
            'role_distribution': role_distribution,
            'experience_distribution': experience_distribution,
            'recent_analyses': recent_analyses,
            'total_feedback': feedback_stats['total_feedback'],
            'avg_rating': round(feedback_stats['avg_rating'] or 0, 2),
            'rating_distribution': rating_distribution
        }
    
    def get_all_analyses(self):
        """Get all analysis records"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                id, user_name, user_email, user_phone, filename,
                predicted_role, experience_level, overall_score,
                ats_score, skills_count, created_at
            FROM analyses
            ORDER BY created_at DESC
        ''')
        
        analyses = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return analyses
    
    def get_all_feedback(self):
        """Get all feedback records"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, email, rating, comment, created_at
            FROM feedback
            ORDER BY created_at DESC
        ''')
        
        feedback = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return feedback

