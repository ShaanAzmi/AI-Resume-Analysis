# SmartCV Analyzer - Complete Setup Guide

## 📋 Prerequisites

Before you begin, ensure you have:
- Python 3.8 or higher installed
- pip (Python package manager)
- Internet connection (for downloading dependencies)
- A PDF resume for testing

## 🚀 Quick Start (5 Minutes)

### Step 1: Navigate to Project Directory
```bash
cd c:\Users\SHAAN\Downloads\AI-Resume-Analyzer-main\AI-Resume-Analyzer-main
```

### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# You should see (venv) in your terminal
```

### Step 3: Install Dependencies
```bash
# Install all required packages
pip install -r requirements.txt

# Download spaCy language model
python -m spacy download en_core_web_sm
```

### Step 4: Run the Application
```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
* Running on http://0.0.0.0:5000
```

### Step 5: Open in Browser
Open your browser and go to:
```
http://localhost:5000
```

## 🎯 Testing the Application

### Test User Flow:

1. **Homepage**
   - Fill in your name, email, phone
   - Upload a PDF resume
   - Click "Analyze Resume"

2. **View Results**
   - Check the 4 score cards
   - Review extracted information
   - See skill recommendations
   - Read improvement tips

3. **Submit Feedback**
   - Scroll to feedback section
   - Rate the service (1-5 stars)
   - Add a comment
   - Submit

### Test Admin Dashboard:

1. **Access Admin**
   - Go to `http://localhost:5000/admin`
   
2. **Login**
   - Username: `admin`
   - Password: `smartcv2024`

3. **View Analytics**
   - Check statistics cards
   - View charts (role distribution, experience levels, ratings)
   - Browse recent analyses
   - Download CSV data

## 📁 Project Structure Explained

```
SmartCV-Analyzer/
│
├── app.py                          # Main Flask application (START HERE)
│   └── Routes: /, /analyze, /admin, /feedback
│
├── modules/                        # Core logic modules
│   ├── resume_parser.py           # NLP-based resume parsing
│   │   └── ResumeAnalyzer class
│   ├── recommendations.py         # Recommendation engine
│   │   └── RecommendationEngine class
│   ├── scoring.py                 # Scoring algorithms
│   │   └── ResumeScorer class
│   └── database.py                # Database operations
│       └── DatabaseManager class
│
├── templates/                      # HTML templates
│   ├── index.html                 # Main user interface
│   └── admin.html                 # Admin dashboard
│
├── static/                         # Static files
│   ├── css/
│   │   └── style.css              # All styling
│   └── js/
│       ├── main.js                # Main page JavaScript
│       └── admin.js               # Admin page JavaScript
│
├── uploads/                        # Uploaded resumes (auto-created)
├── data/                          # SQLite database (auto-created)
│   └── smartcv.db
│
├── requirements.txt               # Python dependencies
├── PROJECT_README.md              # Project documentation
├── PRESENTATION_GUIDE.md          # 4-part presentation guide
└── SETUP_GUIDE.md                # This file
```

## 🔧 Troubleshooting

### Issue 1: "Module not found" error
```bash
# Solution: Ensure virtual environment is activated
venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue 2: spaCy model not found
```bash
# Solution: Download the model
python -m spacy download en_core_web_sm

# Verify installation
python -c "import spacy; nlp = spacy.load('en_core_web_sm'); print('Success!')"
```

### Issue 3: Port 5000 already in use
```bash
# Solution: Use a different port
# Edit app.py, change last line to:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue 4: Database errors
```bash
# Solution: Delete and recreate database
# Delete data/smartcv.db
# Restart application (it will auto-create)
```

### Issue 5: PDF not uploading
- Check file size (max 16MB)
- Ensure it's a PDF file
- Try a different PDF
- Check browser console for errors (F12)

## 🧪 Testing Checklist

- [ ] Application starts without errors
- [ ] Homepage loads correctly
- [ ] Can upload PDF resume
- [ ] Analysis completes successfully
- [ ] All 4 scores display
- [ ] Skills are extracted
- [ ] Recommendations appear
- [ ] Feedback form works
- [ ] Admin login works
- [ ] Admin dashboard shows data
- [ ] Charts render correctly
- [ ] CSV export works

## 📊 Sample Test Data

### Test Resume Requirements:
Your test PDF should have:
- Name at the top
- Email address
- Phone number
- Skills section
- Education section
- Experience/Projects section

### Expected Results:
- Overall Score: 60-85 (depending on resume quality)
- ATS Score: 50-80
- Completeness: 60-90
- Keyword Density: 40-100
- Predicted Role: Based on skills
- 5-10 skills extracted
- 3-8 recommended skills
- 3 course recommendations
- 2-5 improvement tips

## 🎨 Customization Guide

### Change Colors:
Edit `static/css/style.css`:
```css
:root {
    --primary-color: #6366f1;    /* Change this */
    --secondary-color: #8b5cf6;  /* And this */
}
```

### Add New Skills:
Edit `modules/resume_parser.py`:
```python
skill_database = {
    'programming': ['python', 'java', 'YOUR_SKILL'],
    # Add more skills here
}
```

### Add New Job Roles:
Edit `modules/recommendations.py`:
```python
self.role_keywords = {
    'Your New Role': {
        'keywords': ['skill1', 'skill2'],
        'skills_to_add': ['skill3', 'skill4'],
        'courses': [...]
    }
}
```

### Change Admin Password:
Edit `app.py`:
```python
if username == 'admin' and password == 'YOUR_NEW_PASSWORD':
```

## 🚀 Deployment (Optional)

### Deploy to Heroku:

1. **Install Heroku CLI**
2. **Create Procfile:**
```
web: gunicorn app:app
```

3. **Add to requirements.txt:**
```
gunicorn==21.2.0
```

4. **Deploy:**
```bash
heroku login
heroku create your-app-name
git push heroku main
```

### Deploy to PythonAnywhere:

1. Upload files to PythonAnywhere
2. Create virtual environment
3. Install dependencies
4. Configure WSGI file
5. Reload web app

## 📝 Development Tips

### Running in Debug Mode:
```python
# app.py already has debug=True
# This enables:
# - Auto-reload on code changes
# - Detailed error messages
# - Interactive debugger
```

### Viewing Database:
```bash
# Install DB Browser for SQLite
# Open data/smartcv.db
# View tables and data
```

### Testing API Endpoints:
```bash
# Use Postman or curl
curl -X POST http://localhost:5000/analyze \
  -F "resume=@test.pdf" \
  -F "name=Test User" \
  -F "email=test@example.com"
```

## 🎓 Learning Resources

### Understanding the Code:

1. **Start with app.py**
   - Read the routes
   - Understand request/response flow

2. **Then modules/resume_parser.py**
   - See how NLP works
   - Understand text extraction

3. **Then modules/scoring.py**
   - Learn scoring algorithms
   - Understand calculations

4. **Finally templates/index.html**
   - See how UI is structured
   - Understand JavaScript interactions

### Key Concepts to Study:

- **Flask**: Web framework basics
- **spaCy**: NLP library
- **SQLite**: Database operations
- **REST API**: HTTP methods
- **JavaScript**: DOM manipulation
- **Chart.js**: Data visualization

## 🐛 Common Errors & Solutions

### Error: "Address already in use"
```bash
# Kill process on port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Or change port in app.py
```

### Error: "No module named 'flask'"
```bash
# Virtual environment not activated
venv\Scripts\activate
```

### Error: "Can't find spacy model"
```bash
python -m spacy download en_core_web_sm
```

### Error: "Database is locked"
```bash
# Close all connections
# Restart application
```

## 📞 Support

If you encounter issues:

1. Check this guide first
2. Read error messages carefully
3. Google the specific error
4. Check Flask/spaCy documentation
5. Ask your team members

## ✅ Final Checklist

Before presenting:

- [ ] Application runs without errors
- [ ] Tested with multiple resumes
- [ ] Admin dashboard works
- [ ] All team members can run it
- [ ] Presentation guide reviewed
- [ ] Demo resume prepared
- [ ] Screenshots taken
- [ ] Backup of working code

## 🎉 You're Ready!

Your SmartCV Analyzer is now set up and ready to use. Good luck with your project presentation!

---

**Quick Commands Reference:**

```bash
# Activate environment
venv\Scripts\activate

# Run application
python app.py

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm
```

**Important URLs:**
- Main App: http://localhost:5000
- Admin: http://localhost:5000/admin
- Admin Login: admin / smartcv2024

