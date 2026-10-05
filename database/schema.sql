-- =====================================================
-- AI-Powered Academia–Industry Collaboration Portal for Skill Mapping, Internships and Placement
-- Database Schema
-- =====================================================

CREATE DATABASE IF NOT EXISTS career_recommendation_db;

USE career_recommendation_db;


-- =====================================================
-- 1. USERS
-- Login / Registration information
-- =====================================================

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('student', 'admin') DEFAULT 'student',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- =====================================================
-- 2. STUDENT PROFILES
-- Student's academic and career information
-- =====================================================

CREATE TABLE IF NOT EXISTS student_profiles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    education VARCHAR(150),
    branch VARCHAR(100),
    university VARCHAR(150),
    graduation_year INT,
    cgpa DECIMAL(4,2),
    projects TEXT,
    certifications TEXT,
    interests TEXT,
    preferred_location VARCHAR(100),
    preferred_job_type VARCHAR(50),

    FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);


-- =====================================================
-- 3. SKILLS
-- Master list of technical/non-technical skills
-- =====================================================

CREATE TABLE IF NOT EXISTS skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    skill_name VARCHAR(100) NOT NULL UNIQUE,
    category VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- =====================================================
-- 4. STUDENT SKILLS
-- Many-to-many relationship:
-- Student <-> Skills
-- =====================================================

CREATE TABLE IF NOT EXISTS student_skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    skill_id INT NOT NULL,
    proficiency_level ENUM(
        'Beginner',
        'Intermediate',
        'Advanced',
        'Expert'
    ) DEFAULT 'Beginner',

    FOREIGN KEY (student_id)
        REFERENCES student_profiles(id)
        ON DELETE CASCADE,

    FOREIGN KEY (skill_id)
        REFERENCES skills(id)
        ON DELETE CASCADE,

    UNIQUE(student_id, skill_id)
);


-- =====================================================
-- 5. CAREER ROLES
-- Career paths that the system can recommend
-- =====================================================

CREATE TABLE IF NOT EXISTS career_roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(150) NOT NULL UNIQUE,
    description TEXT,
    required_education VARCHAR(200),
    career_category VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- =====================================================
-- 6. CAREER SKILLS
-- Required skills for each career role
-- =====================================================

CREATE TABLE IF NOT EXISTS career_skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    career_id INT NOT NULL,
    skill_id INT NOT NULL,
    importance ENUM(
        'Low',
        'Medium',
        'High'
    ) DEFAULT 'Medium',

    FOREIGN KEY (career_id)
        REFERENCES career_roles(id)
        ON DELETE CASCADE,

    FOREIGN KEY (skill_id)
        REFERENCES skills(id)
        ON DELETE CASCADE,

    UNIQUE(career_id, skill_id)
);


-- =====================================================
-- 7. JOBS
-- Job and internship listings
-- =====================================================

CREATE TABLE IF NOT EXISTS jobs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_title VARCHAR(200) NOT NULL,
    company_name VARCHAR(150),
    location VARCHAR(100),
    job_type ENUM(
        'Internship',
        'Full Time',
        'Part Time',
        'Contract'
    ) DEFAULT 'Full Time',
    experience_required VARCHAR(100),
    salary VARCHAR(100),
    description TEXT,
    application_url VARCHAR(500),
    posted_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- =====================================================
-- 8. JOB SKILLS
-- Required skills for each job
-- =====================================================

CREATE TABLE IF NOT EXISTS job_skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_id INT NOT NULL,
    skill_id INT NOT NULL,
    importance ENUM(
        'Low',
        'Medium',
        'High'
    ) DEFAULT 'Medium',

    FOREIGN KEY (job_id)
        REFERENCES jobs(id)
        ON DELETE CASCADE,

    FOREIGN KEY (skill_id)
        REFERENCES skills(id)
        ON DELETE CASCADE,

    UNIQUE(job_id, skill_id)
);


-- =====================================================
-- 9. RESUMES
-- Uploaded student resumes
-- =====================================================

CREATE TABLE IF NOT EXISTS resumes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    file_path VARCHAR(500),
    extracted_text LONGTEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (student_id)
        REFERENCES student_profiles(id)
        ON DELETE CASCADE
);


-- =====================================================
-- 10. RECOMMENDATIONS
-- AI/ML-generated recommendations
-- =====================================================

CREATE TABLE IF NOT EXISTS recommendations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    recommendation_type ENUM(
        'Career',
        'Job',
        'Skill'
    ) NOT NULL,
    recommended_id INT,
    recommended_name VARCHAR(200),
    match_score DECIMAL(5,2),
    reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (student_id)
        REFERENCES student_profiles(id)
        ON DELETE CASCADE
);


-- =====================================================
-- 11. SAVED JOBS
-- Jobs saved/bookmarked by students
-- =====================================================

CREATE TABLE IF NOT EXISTS saved_jobs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    job_id INT NOT NULL,
    saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (student_id)
        REFERENCES student_profiles(id)
        ON DELETE CASCADE,

    FOREIGN KEY (job_id)
        REFERENCES jobs(id)
        ON DELETE CASCADE,

    UNIQUE(student_id, job_id)
);


-- =====================================================
-- DATABASE STRUCTURE COMPLETED
-- =====================================================