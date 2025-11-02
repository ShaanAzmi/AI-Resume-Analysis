# SmartCV Analyzer - AI-Powered Resume Intelligence System

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![spaCy](https://img.shields.io/badge/spaCy-3.7.2-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

An intelligent resume analysis system powered by Natural Language Processing and Machine Learning that helps job seekers optimize their resumes for better career opportunities.

## 🌟 Features

### Core Functionality
- **AI-Powered Resume Parsing** - Extract information from PDF resumes using advanced NLP
- **Multi-Score System** - Comprehensive evaluation with 4 different scores:
  - Overall Score (weighted average)
  - ATS Compatibility Score
  - Completeness Score
  - Keyword Density Score
- **Career Predictions** - Predict suitable job roles with confidence percentages
- **Personalized Recommendations** - Get skill suggestions, course recommendations, and improvement tips
- **Admin Analytics Dashboard** - Track usage statistics with interactive charts

### What Makes Us Unique
✅ Multi-dimensional scoring (not just one score)  
✅ ATS compatibility analysis  
✅ Keyword density optimization  
✅ Role-specific course recommendations  
✅ Modern, responsive web interface  
✅ Real-time analytics dashboard  
✅ Privacy-focused (minimal data collection)  

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**
```bash
cd SmartCV-Analyzer
```

2. **Create virtual environment**
```bash
python -m venv venv
```

3. **Activate virtual environment**
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Download spaCy language model**
```bash
python -m spacy download en_core_web_sm
```

6. **Run the application**
```bash
python app.py
```

7. **Open in browser**
```
Main App: http://localhost:5000
Admin Dashboard: http://localhost:5000/admin
```

### Admin Credentials
- **Username:** admin
- **Password:** smartcv2024

## 📊 How It Works

### 1. Resume Upload
Users upload their PDF resume through a clean, modern interface with drag-and-drop support.

### 2. AI Processing
Our NLP engine (powered by spaCy) extracts:
- Personal information (name, email, phone)
- Skills (200+ skill database)
- Education details
- Experience level
- Certifications

### 3. Role Prediction
The system predicts suitable job roles from 6 categories:
- Data Scientist
- Full Stack Developer
- Mobile App Developer
- DevOps Engineer
- UI/UX Designer
- Cloud Architect

### 4. Multi-Score Analysis

**ATS Score (0-100):**
- Essential sections: 40 points
- Contact information: 20 points
- Action verbs: 20 points
- Quantifiable achievements: 20 points

**Completeness Score (0-100):**
- Personal info: 20 points
- Skills count: 25 points
- Education: 20 points
- Experience level: 15 points
- Certifications: 10 points
- Page count: 10 points

**Keyword Density (0-100):**
- Optimal range: 2-5% = 100 points
- Prevents keyword stuffing

**Overall Score:**
- Weighted average: ATS × 40% + Completeness × 40% + Keywords × 20%

### 5. Personalized Recommendations
- **Skills to Add:** Based on predicted role
- **Courses:** Relevant online courses from Coursera, Udemy, Google
- **Improvement Tips:** Categorized by priority (Critical/Warning/Improvement)

## 🛠️ Technology Stack

### Backend
- **Flask 3.0.0** - Web framework
- **spaCy 3.7.2** - Natural Language Processing
- **pdfminer.six** - PDF text extraction
- **SQLite3** - Database

### Frontend
- **HTML5/CSS3** - Structure and styling
- **JavaScript (Vanilla)** - Interactivity
- **Chart.js** - Data visualization
- **Font Awesome** - Icons

### AI/ML
- **Named Entity Recognition (NER)** - Extract person names
- **Pattern Matching** - Email, phone, skills extraction
- **Keyword Analysis** - Role prediction and density calculation
- **Multi-dimensional Scoring** - Comprehensive evaluation

## 📁 Project Structure

```
SmartCV-Analyzer/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── modules/
│   ├── resume_parser.py       # NLP-based resume parsing
│   ├── recommendations.py     # Role prediction & recommendations
│   ├── scoring.py             # Multi-score calculation
│   └── database.py            # SQLite database operations
├── templates/
│   ├── index.html             # Main user interface
│   └── admin.html             # Admin dashboard
├── static/
│   ├── css/
│   │   └── style.css          # Complete styling
│   └── js/
│       ├── main.js            # Main page JavaScript
│       └── admin.js           # Admin dashboard JavaScript
├── data/
│   └── smartcv.db             # SQLite database (auto-created)
├── uploads/                    # Uploaded resumes (auto-created)
└── docs/
    ├── PROJECT_README.md      # Detailed documentation
    ├── SETUP_GUIDE.md         # Installation guide
    ├── PRESENTATION_GUIDE.md  # 4-part presentation guide
    ├── HOW_TO_PRESENT.md      # Presentation scripts
    ├── QUICK_REFERENCE.md     # Quick reference card
    └── PROJECT_SUMMARY.md     # Project summary
```

## 📖 Documentation

- **[PROJECT_README.md](PROJECT_README.md)** - Complete project documentation
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Installation and troubleshooting
- **[PRESENTATION_GUIDE.md](PRESENTATION_GUIDE.md)** - Detailed 4-part presentation guide
- **[HOW_TO_PRESENT.md](HOW_TO_PRESENT.md)** - Complete presentation scripts
- **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Quick reference for team
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Comprehensive overview

## 🎯 Use Cases

1. **Job Seekers** - Optimize resumes before applying
2. **Students** - Prepare resumes for internships and placements
3. **Career Counselors** - Help clients improve their resumes
4. **Recruiters** - Quick resume quality assessment
5. **Educational Institutions** - Train students on resume writing

## 🔒 Privacy & Security

- All data stored locally in SQLite database
- No external data sharing
- Minimal data collection (name, email, phone only)
- Session-based admin authentication
- Secure file upload validation

## 🚀 Future Enhancements

- [ ] Support for DOCX format
- [ ] Multi-language support
- [ ] Resume template generator
- [ ] LinkedIn profile integration
- [ ] Job matching recommendations
- [ ] Resume comparison feature
- [ ] Export analysis as PDF report
- [ ] OAuth authentication for admin

## 🤝 Contributing

This is an academic project. For suggestions or improvements, please contact the team.

## 📝 License

This project is licensed under the MIT License.

## 👥 Team

Developed as a final year project by a team of 4 members.

**Project Type:** Academic Project  
**Domain:** Artificial Intelligence, Natural Language Processing, Web Development  
**Year:** 2024-2025  

## 📞 Support

For issues or questions:
1. Check the [SETUP_GUIDE.md](SETUP_GUIDE.md) for troubleshooting
2. Review the [PROJECT_README.md](PROJECT_README.md) for detailed information
3. Contact the development team

## 🎓 Academic Context

This project demonstrates:
- Full-stack web development skills
- AI/ML implementation (NLP, spaCy)
- Database design and management
- Software architecture principles
- User experience design
- Project documentation

## ⭐ Key Statistics

- **15 files** created
- **2,000+ lines** of code
- **200+ skills** in database
- **6 job roles** for prediction
- **4 scoring metrics**
- **10+ technologies** used
- **20+ features** implemented

## 🎉 Acknowledgments

- spaCy team for the excellent NLP library
- Flask community for the web framework
- Chart.js for data visualization
- All open-source contributors

---

**Built with ❤️ using Python, Flask, and spaCy**

**SmartCV Analyzer - Making Resume Optimization Intelligent** 🚀

