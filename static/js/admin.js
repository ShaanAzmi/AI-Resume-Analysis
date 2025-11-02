// Admin Dashboard JavaScript

document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');
    const loginSection = document.getElementById('loginSection');
    const dashboardSection = document.getElementById('dashboardSection');
    const logoutBtn = document.getElementById('logoutBtn');
    const loginError = document.getElementById('loginError');
    
    // Login
    loginForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;
        
        try {
            const response = await fetch('/admin/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ username, password })
            });
            
            const data = await response.json();
            
            if (data.success) {
                loginSection.style.display = 'none';
                dashboardSection.style.display = 'block';
                logoutBtn.style.display = 'block';
                loadDashboardData();
            } else {
                loginError.textContent = 'Invalid credentials';
            }
        } catch (error) {
            console.error('Error:', error);
            loginError.textContent = 'Login failed';
        }
    });
    
    // Logout
    logoutBtn.addEventListener('click', function() {
        loginSection.style.display = 'block';
        dashboardSection.style.display = 'none';
        logoutBtn.style.display = 'none';
        loginForm.reset();
    });
    
    // Download CSV
    document.getElementById('downloadBtn').addEventListener('click', function() {
        downloadCSV();
    });
});

async function loadDashboardData() {
    try {
        // Load statistics
        const statsResponse = await fetch('/admin/stats');
        const stats = await statsResponse.json();
        
        // Update stats cards
        document.getElementById('totalAnalyses').textContent = stats.total_analyses;
        document.getElementById('avgOverallScore').textContent = stats.avg_overall_score;
        document.getElementById('avgAtsScore').textContent = stats.avg_ats_score;
        document.getElementById('totalFeedback').textContent = stats.total_feedback;
        
        // Create charts
        createRoleChart(stats.role_distribution);
        createExperienceChart(stats.experience_distribution);
        createRatingChart(stats.rating_distribution);
        
        // Load recent analyses
        loadRecentAnalyses(stats.recent_analyses);
        
        // Load all data
        const dataResponse = await fetch('/admin/data');
        const allData = await dataResponse.json();
        loadAllData(allData);
        
    } catch (error) {
        console.error('Error loading dashboard:', error);
    }
}

function createRoleChart(data) {
    const ctx = document.getElementById('roleChart').getContext('2d');
    
    new Chart(ctx, {
        type: 'pie',
        data: {
            labels: data.map(d => d.predicted_role),
            datasets: [{
                data: data.map(d => d.count),
                backgroundColor: [
                    '#6366f1',
                    '#8b5cf6',
                    '#10b981',
                    '#f59e0b',
                    '#ef4444',
                    '#06b6d4'
                ]
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}

function createExperienceChart(data) {
    const ctx = document.getElementById('experienceChart').getContext('2d');
    
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: data.map(d => d.experience_level),
            datasets: [{
                data: data.map(d => d.count),
                backgroundColor: [
                    '#10b981',
                    '#f59e0b',
                    '#6366f1',
                    '#ef4444'
                ]
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}

function createRatingChart(data) {
    const ctx = document.getElementById('ratingChart').getContext('2d');
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(d => `${d.rating} Stars`),
            datasets: [{
                label: 'Number of Ratings',
                data: data.map(d => d.count),
                backgroundColor: '#6366f1'
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

function loadRecentAnalyses(data) {
    const tbody = document.getElementById('recentTableBody');
    
    tbody.innerHTML = data.map(item => `
        <tr>
            <td>${item.user_name}</td>
            <td>${item.predicted_role}</td>
            <td>${item.overall_score}</td>
            <td>${new Date(item.created_at).toLocaleDateString()}</td>
        </tr>
    `).join('');
}

function loadAllData(data) {
    const tbody = document.getElementById('allDataTableBody');
    
    tbody.innerHTML = data.map(item => `
        <tr>
            <td>${item.id}</td>
            <td>${item.user_name}</td>
            <td>${item.user_email || '-'}</td>
            <td>${item.user_phone || '-'}</td>
            <td>${item.predicted_role}</td>
            <td>${item.experience_level}</td>
            <td>${item.overall_score}</td>
            <td>${item.ats_score}</td>
            <td>${item.skills_count}</td>
            <td>${new Date(item.created_at).toLocaleDateString()}</td>
        </tr>
    `).join('');
}

async function downloadCSV() {
    try {
        const response = await fetch('/admin/data');
        const data = await response.json();
        
        // Create CSV content
        const headers = ['ID', 'Name', 'Email', 'Phone', 'Role', 'Experience', 'Score', 'ATS Score', 'Skills Count', 'Date'];
        const csvContent = [
            headers.join(','),
            ...data.map(item => [
                item.id,
                item.user_name,
                item.user_email || '',
                item.user_phone || '',
                item.predicted_role,
                item.experience_level,
                item.overall_score,
                item.ats_score,
                item.skills_count,
                new Date(item.created_at).toLocaleDateString()
            ].join(','))
        ].join('\n');
        
        // Download
        const blob = new Blob([csvContent], { type: 'text/csv' });
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'smartcv_data.csv';
        a.click();
        window.URL.revokeObjectURL(url);
        
    } catch (error) {
        console.error('Error downloading CSV:', error);
    }
}

