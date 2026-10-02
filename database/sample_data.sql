USE career_recommendation_db;

-- ============================================
-- 1. USERS
-- ============================================

INSERT INTO users
(id, full_name, email, password_hash, role)
VALUES
(1, 'Demo Student', 'student@example.com', 'demo_password_hash', 'student'),
(2, 'Admin User', 'admin@example.com', 'demo_admin_hash', 'admin');


-- ============================================
-- 2. STUDENT PROFILE
-- ============================================

INSERT INTO student_profiles
(id, user_id, education, branch, university, graduation_year,
 cgpa, projects, certifications, interests,
 preferred_location, preferred_job_type)
VALUES
(
    1,
    1,
    'B.Tech',
    'Computer Science and Engineering - AI & ML',
    'Engineering University',
    2027,
    7.20,
    'Career Recommendation System, Student Management System',
    'Python Certificate, Data Science Certificate',
    'Data Science, Machine Learning, Artificial Intelligence',
    'Pune',
    'Full Time'
);


-- ============================================
-- 3. SKILLS
-- ============================================

INSERT INTO skills
(id, skill_name, category)
VALUES
(1, 'Python', 'Programming'),
(2, 'SQL', 'Database'),
(3, 'Machine Learning', 'AI/ML'),
(4, 'Pandas', 'Data Science'),
(5, 'NumPy', 'Data Science'),
(6, 'Scikit-learn', 'Machine Learning'),
(7, 'Excel', 'Data Analytics'),
(8, 'Power BI', 'Data Visualization'),
(9, 'Statistics', 'Data Science'),
(10, 'Deep Learning', 'AI/ML'),
(11, 'HTML', 'Web Development'),
(12, 'CSS', 'Web Development'),
(13, 'JavaScript', 'Web Development'),
(14, 'Flask', 'Backend Development'),
(15, 'Git', 'Development Tools');


-- ============================================
-- 4. STUDENT SKILLS
-- ============================================

INSERT INTO student_skills
(id, student_id, skill_id, proficiency_level)
VALUES
(1, 1, 1, 'Intermediate'),
(2, 1, 2, 'Intermediate'),
(3, 1, 3, 'Beginner'),
(4, 1, 4, 'Intermediate'),
(5, 1, 5, 'Intermediate'),
(6, 1, 6, 'Beginner'),
(7, 1, 7, 'Beginner'),
(8, 1, 11, 'Intermediate'),
(9, 1, 12, 'Intermediate'),
(10, 1, 13, 'Beginner'),
(11, 1, 15, 'Beginner');


-- ============================================
-- 5. CAREER ROLES
-- ============================================

INSERT INTO career_roles
(id, role_name, description, required_education, career_category)
VALUES
(
    1,
    'Data Analyst',
    'Analyzes data and creates reports, dashboards and business insights.',
    'B.Tech / BCA / B.Sc / MCA',
    'Data'
),
(
    2,
    'Data Scientist',
    'Uses statistics, machine learning and programming to solve data problems.',
    'B.Tech / B.E / MCA / M.Sc',
    'Data Science'
),
(
    3,
    'Machine Learning Engineer',
    'Builds and deploys machine learning models for real-world applications.',
    'B.Tech / B.E / MCA',
    'Artificial Intelligence'
),
(
    4,
    'Software Developer',
    'Develops software applications using programming and development tools.',
    'B.Tech / B.E / MCA / BCA',
    'Software Development'
);


-- ============================================
-- 6. CAREER SKILLS
-- ============================================

INSERT INTO career_skills
(id, career_id, skill_id, importance)
VALUES

-- Data Analyst
(1, 1, 1, 'High'),
(2, 1, 2, 'High'),
(3, 1, 7, 'High'),
(4, 1, 8, 'High'),
(5, 1, 9, 'Medium'),
(6, 1, 4, 'Medium'),

-- Data Scientist
(7, 2, 1, 'High'),
(8, 2, 2, 'High'),
(9, 2, 3, 'High'),
(10, 2, 4, 'High'),
(11, 2, 5, 'Medium'),
(12, 2, 6, 'High'),
(13, 2, 9, 'High'),
(14, 2, 10, 'Medium'),

-- Machine Learning Engineer
(15, 3, 1, 'High'),
(16, 3, 3, 'High'),
(17, 3, 6, 'High'),
(18, 3, 10, 'High'),
(19, 3, 2, 'Medium'),
(20, 3, 15, 'Medium'),

-- Software Developer
(21, 4, 1, 'High'),
(22, 4, 11, 'Medium'),
(23, 4, 12, 'Medium'),
(24, 4, 13, 'High'),
(25, 4, 14, 'Medium'),
(26, 4, 15, 'High');


-- ============================================
-- 7. JOBS
-- ============================================

INSERT INTO jobs
(id, job_title, company_name, location, job_type,
 experience_required, salary, description,
 application_url, posted_date)
VALUES
(
    1,
    'Junior Data Analyst',
    'ABC Analytics',
    'Pune',
    'Full Time',
    '0-1 Years',
    '₹3-5 LPA',
    'Entry-level role involving SQL, Excel, Python and data analysis.',
    'https://example.com/job1',
    '2026-09-01'
),
(
    2,
    'Data Science Intern',
    'Tech Solutions',
    'Mumbai',
    'Internship',
    'Fresher',
    '₹15,000/month',
    'Internship focused on Python, Pandas, Machine Learning and data analysis.',
    'https://example.com/job2',
    '2026-09-05'
),
(
    3,
    'Machine Learning Intern',
    'AI Innovations',
    'Bangalore',
    'Internship',
    'Fresher',
    '₹20,000/month',
    'Work on machine learning models and AI-based applications.',
    'https://example.com/job3',
    '2026-09-08'
),
(
    4,
    'Junior Python Developer',
    'Software Technologies',
    'Pune',
    'Full Time',
    '0-1 Years',
    '₹3-6 LPA',
    'Develop backend applications using Python and Flask.',
    'https://example.com/job4',
    '2026-09-10'
);


-- ============================================
-- 8. JOB SKILLS
-- ============================================

INSERT INTO job_skills
(id, job_id, skill_id, importance)
VALUES

-- Job 1 - Data Analyst
(1, 1, 1, 'High'),
(2, 1, 2, 'High'),
(3, 1, 7, 'High'),
(4, 1, 4, 'Medium'),

-- Job 2 - Data Science Intern
(5, 2, 1, 'High'),
(6, 2, 3, 'High'),
(7, 2, 4, 'High'),
(8, 2, 5, 'Medium'),
(9, 2, 6, 'Medium'),

-- Job 3 - ML Intern
(10, 3, 1, 'High'),
(11, 3, 3, 'High'),
(12, 3, 6, 'High'),
(13, 3, 10, 'Medium'),

-- Job 4 - Python Developer
(14, 4, 1, 'High'),
(15, 4, 14, 'High'),
(16, 4, 13, 'Medium'),
(17, 4, 15, 'Medium');


-- ============================================
-- 9. TEST RECOMMENDATIONS
-- ============================================

INSERT INTO recommendations
(id, student_id, recommendation_type,
 recommended_id, recommended_name, match_score, reason)
VALUES
(
    1,
    1,
    'Career',
    1,
    'Data Analyst',
    82.50,
    'Strong match based on Python, SQL, Pandas and data analysis skills.'
),
(
    2,
    1,
    'Career',
    2,
    'Data Scientist',
    74.30,
    'Good match based on Python, Machine Learning and data science skills.'
);


-- ============================================
-- 10. SAVED JOB
-- ============================================

INSERT INTO saved_jobs
(id, student_id, job_id)
VALUES
(1, 1, 1);