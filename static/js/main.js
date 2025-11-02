// SmartCV Analyzer - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // File upload handling
    const fileInput = document.getElementById('resume');
    const fileLabel = document.querySelector('.file-label span');
    const fileName = document.getElementById('fileName');
    
    fileInput.addEventListener('change', function(e) {
        if (e.target.files.length > 0) {
            const file = e.target.files[0];
            fileName.textContent = `Selected: ${file.name}`;
            fileLabel.textContent = file.name;
        }
    });
    
    // Drag and drop
    const fileUpload = document.querySelector('.file-upload');
    
    fileUpload.addEventListener('dragover', function(e) {
        e.preventDefault();
        fileUpload.classList.add('dragover');
    });
    
    fileUpload.addEventListener('dragleave', function() {
        fileUpload.classList.remove('dragover');
    });
    
    fileUpload.addEventListener('drop', function(e) {
        e.preventDefault();
        fileUpload.classList.remove('dragover');
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            fileInput.files = files;
            fileName.textContent = `Selected: ${files[0].name}`;
            fileLabel.textContent = files[0].name;
        }
    });
    
    // Form submission
    const uploadForm = document.getElementById('uploadForm');
    const loading = document.getElementById('loading');
    const resultsSection = document.getElementById('results');
    
    uploadForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const formData = new FormData(uploadForm);
        
        // Show loading
        loading.style.display = 'block';
        uploadForm.style.display = 'none';
        
        try {
            const response = await fetch('/analyze', {
                method: 'POST',
                body: formData
            });
            
            if (!response.ok) {
                throw new Error('Analysis failed');
            }
            
            const data = await response.json();
            
            // Hide loading
            loading.style.display = 'none';
            
            // Display results
            displayResults(data);
            
            // Scroll to results
            resultsSection.scrollIntoView({ behavior: 'smooth' });
            
        } catch (error) {
            console.error('Error:', error);
            alert('Failed to analyze resume. Please try again.');
            loading.style.display = 'none';
            uploadForm.style.display = 'block';
        }
    });
    
    // Rating stars
    const ratingStars = document.querySelectorAll('#ratingStars i');
    const ratingInput = document.getElementById('rating');
    
    ratingStars.forEach(star => {
        star.addEventListener('click', function() {
            const rating = this.getAttribute('data-rating');
            ratingInput.value = rating;
            
            ratingStars.forEach(s => {
                s.classList.remove('fas', 'active');
                s.classList.add('far');
            });
            
            for (let i = 0; i < rating; i++) {
                ratingStars[i].classList.remove('far');
                ratingStars[i].classList.add('fas', 'active');
            }
        });
    });
    
    // Feedback form
    const feedbackForm = document.getElementById('feedbackForm');
    
    feedbackForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const data = {
            name: document.getElementById('feedbackName').value,
            email: document.getElementById('feedbackEmail').value,
            rating: parseInt(ratingInput.value),
            comment: document.getElementById('comment').value
        };
        
        if (data.rating === 0) {
            alert('Please select a rating');
            return;
        }
        
        try {
            const response = await fetch('/feedback', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });
            
            if (response.ok) {
                alert('Thank you for your feedback!');
                feedbackForm.reset();
                ratingStars.forEach(s => {
                    s.classList.remove('fas', 'active');
                    s.classList.add('far');
                });
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Failed to submit feedback');
        }
    });
});

function displayResults(data) {
    const resultsSection = document.getElementById('results');
    resultsSection.style.display = 'block';
    
    // Display scores
    document.getElementById('overallScore').textContent = data.scores.overall_score;
    document.getElementById('overallGrade').textContent = data.scores.grade;
    
    document.getElementById('atsScore').textContent = data.scores.ats_score;
    document.getElementById('atsGrade').textContent = data.scores.breakdown.ats.grade;
    
    document.getElementById('completenessScore').textContent = data.scores.completeness_score;
    document.getElementById('completenessGrade').textContent = data.scores.breakdown.completeness.grade;
    
    document.getElementById('keywordScore').textContent = data.scores.keyword_density;
    document.getElementById('keywordGrade').textContent = data.scores.breakdown.keyword_density.grade;
    
    // Personal info
    const personalInfo = document.getElementById('personalInfo');
    personalInfo.innerHTML = `
        <p><strong>Name:</strong> ${data.personal_info.name}</p>
        <p><strong>Email:</strong> ${data.personal_info.email || 'Not found'}</p>
        <p><strong>Phone:</strong> ${data.personal_info.phone || 'Not found'}</p>
        <p><strong>Degree:</strong> ${data.personal_info.degree}</p>
    `;
    
    // Predictions
    const predictions = document.getElementById('predictions');
    predictions.innerHTML = `
        <p><strong>Predicted Role:</strong> ${data.predictions.predicted_role}</p>
        <p><strong>Confidence:</strong> ${data.predictions.confidence}%</p>
        <p><strong>Experience Level:</strong> ${data.extracted_data.experience_level}</p>
        <p><strong>Suitable Industries:</strong> ${data.predictions.suitable_industries.join(', ')}</p>
    `;
    
    // Skills
    const skills = document.getElementById('skills');
    skills.innerHTML = data.extracted_data.skills.map(skill => 
        `<span class="skill-tag">${skill}</span>`
    ).join('');
    
    // Skill recommendations
    const skillRecs = document.getElementById('skillRecommendations');
    skillRecs.innerHTML = data.recommendations.skills_to_add.map(skill => 
        `<span class="skill-tag">${skill}</span>`
    ).join('');
    
    // Courses
    const courses = document.getElementById('courses');
    courses.innerHTML = data.recommendations.courses.map(course => `
        <div class="course-item">
            <a href="${course.url}" target="_blank">${course.name}</a>
            <p>Provider: ${course.provider}</p>
        </div>
    `).join('');
    
    // Improvements
    const improvements = document.getElementById('improvements');
    improvements.innerHTML = data.recommendations.improvements.map(item => `
        <div class="improvement-item ${item.type}">
            <strong>${item.section}:</strong> ${item.tip}
        </div>
    `).join('');
}

