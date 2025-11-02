# SmartCV Analyzer - AI-Powered Resume Intelligence System

An advanced resume analysis tool that uses Natural Language Processing (NLP) and Machine Learning to provide intelligent insights, recommendations, and ATS compatibility scores.

## 🌟 Features

### Core Functionality
- **AI-Powered Resume Parsing**: Extracts personal information, skills, education, and experience using NLP
- **Career Prediction**: Predicts suitable job roles based on skills analysis
- **ATS Compatibility Score**: Measures how well your resume works with Applicant Tracking Systems
- **Completeness Analysis**: Evaluates resume completeness and structure
- **Keyword Optimization**: Analyzes keyword density and distribution
- **Personalized Recommendations**: 
  - Skills to add based on predicted role
  - Relevant courses and certifications
  - Resume improvement tips
- **Admin Analytics Dashboard**: Comprehensive analytics with charts and data export

### Unique Features (What Makes This Project Different)
1. **Multi-Score System**: Overall, ATS, Completeness, and Keyword Density scores
2. **Advanced NLP**: Uses spaCy for Named Entity Recognition and text analysis
3. **Modern Web Interface**: Clean, responsive Flask-based UI (not Streamlit)
4. **Real-time Analytics**: Admin dashboard with interactive charts
5. **Industry-Specific Recommendations**: Tailored advice for 6+ career paths

## 🛠️ Technology Stack

### Backend
- **Python 3.8+**
- **Flask**: Web framework
- **spaCy**: NLP library for text processing
- **pdfminer.six**: PDF text extraction
- **SQLite**: Database for storing analysis data

### Frontend
- **HTML5/CSS3**: Modern, responsive design
- **JavaScript (Vanilla)**: Interactive UI
- **Chart.js**: Data visualization for admin dashboard
- **Font Awesome**: Icons

### AI/ML Components
- **Natural Language Processing (NLP)**: Text analysis and entity extraction
- **Pattern Matching**: Regex-based information extraction
- **Keyword Matching**: Skill and role prediction algorithm
- **Scoring Algorithms**: Multi-factor resume evaluation

## 📋 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone <your-repo-url>
cd SmartCV-Analyzer
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt

# Download spaCy language model
python -m spacy download en_core_web_sm
```

### Step 4: Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

### Admin Credentials
- **Username**: admin
- **Password**: smartcv2024

## 📁 Project Structure

```
SmartCV-Analyzer/
├── app.py                      # Main Flask application
├── modules/
│   ├── resume_parser.py        # NLP-based resume parsing
│   ├── recommendations.py      # Recommendation engine
│   ├── scoring.py             # Scoring algorithms
│   └── database.py            # Database operations
├── templates/
│   ├── index.html             # Main user interface
│   └── admin.html             # Admin dashboard
├── static/
│   ├── css/
│   │   └── style.css          # Styling
│   └── js/
│       ├── main.js            # Main JavaScript
│       └── admin.js           # Admin JavaScript
├── uploads/                    # Uploaded resumes
├── data/                       # SQLite database
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🎯 How It Works

### 1. Resume Upload & Parsing
- User uploads PDF resume
- System extracts text using pdfminer
- spaCy NLP model processes the text
- Named Entity Recognition (NER) extracts personal info
- Pattern matching identifies skills, education, certifications

### 2. AI Analysis
- **Skill Extraction**: Matches against comprehensive skill database (200+ skills)
- **Role Prediction**: Compares skills against 6 role profiles using keyword matching
- **Experience Level Detection**: Analyzes keywords like "EXPERIENCE", "INTERNSHIP"
- **Confidence Calculation**: Measures prediction accuracy based on keyword matches

### 3. Scoring System
- **ATS Score (40%)**: Checks for essential sections, contact info, action verbs, quantifiable achievements
- **Completeness Score (40%)**: Evaluates personal info, skills count, education, certifications
- **Keyword Density (20%)**: Analyzes optimal keyword distribution (2-5% is ideal)
- **Overall Score**: Weighted average of all scores

### 4. Recommendations
- **Skills**: Suggests missing skills for predicted role
- **Courses**: Provides relevant online courses from Coursera, Udemy, etc.
- **Improvements**: Identifies missing sections and areas to enhance

### 5. Analytics
- Stores all analysis data in SQLite database
- Admin dashboard shows:
  - Total analyses and average scores
  - Role and experience distribution (pie charts)
  - User ratings and feedback
  - Exportable data tables

## 🎓 Use Cases

1. **Job Seekers**: Improve resume before applying
2. **Students**: Optimize resume for internships
3. **Career Counselors**: Provide data-driven advice
4. **HR Professionals**: Understand resume quality metrics
5. **Educational Institutions**: Help students with career preparation

## 🔒 Security Notes

- Change admin password in production
- Use environment variables for sensitive data
- Implement proper authentication for production use
- Add file size and type validation
- Sanitize user inputs

## 🚀 Future Enhancements

- [ ] Support for DOCX format
- [ ] PDF report generation
- [ ] Email notifications
- [ ] Multi-language support
- [ ] Integration with job boards
- [ ] Resume comparison feature
- [ ] AI-powered resume writing assistant

## 📊 Database Schema

### analyses table
- id, user_name, user_email, user_phone
- filename, predicted_role, experience_level
- overall_score, ats_score, skills_count
- analysis_data (JSON), created_at

### feedback table
- id, name, email, rating, comment, created_at

## 🤝 Contributing

This is an academic project. Feel free to fork and enhance!

## 📄 License

This project is for educational purposes.

## 👥 Team

[Add your team member names here]

## 🙏 Acknowledgments

- spaCy for NLP capabilities
- Flask framework
- Chart.js for visualizations
- Font Awesome for icons

---

**Note**: This is an educational project demonstrating AI/ML concepts in resume analysis.

