"""
GradSchool Finder V2 - Database Models & Initialization
Uses SQLite for persistent storage
"""

import sqlite3
import os
from datetime import datetime

DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'gradschool.db')

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with tables"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT,
            education_level TEXT,  -- bachelor, master, phd
            gpa REAL,
            toefl_score INTEGER,
            ielts_score REAL,
            jlpt_level TEXT,
            interests TEXT,  -- comma separated
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Labs table (master data)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS labs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lab_id TEXT UNIQUE NOT NULL,  -- e.g., "kitajima"
            name_jp TEXT,
            name_en TEXT NOT NULL,
            professor TEXT,
            department TEXT,
            department_id TEXT,
            faculty TEXT,
            university TEXT,
            country TEXT DEFAULT 'Japan',
            research_area TEXT,
            keywords TEXT,  -- comma separated
            description TEXT,
            student_work TEXT,
            website TEXT,
            campus TEXT,
            building TEXT,
            email TEXT,
            phone TEXT,
            language TEXT,  -- english, japanese, both
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Saved labs (user bookmarks)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS saved_labs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            lab_id INTEGER NOT NULL,
            notes TEXT,  -- user notes
            status TEXT DEFAULT 'interested',  -- interested, applied, accepted, rejected
            saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (lab_id) REFERENCES labs(id),
            UNIQUE(user_id, lab_id)
        )
    ''')
    
    # Applications tracker
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            lab_id INTEGER NOT NULL,
            program_type TEXT,  -- master, doctoral, integrated
            intake TEXT,  -- spring, fall
            schedule TEXT,  -- A-schedule, B-schedule
            status TEXT DEFAULT 'planning',  -- planning, documents, submitted, result
            deadline DATE,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (lab_id) REFERENCES labs(id)
        )
    ''')
    
    # Scholarships table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scholarships (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            name_jp TEXT,
            provider TEXT,  -- MEXT, university, private
            amount TEXT,
            coverage TEXT,  -- tuition, living, both
            requirements TEXT,
            deadline DATE,
            website TEXT,
            eligibility TEXT  -- master, doctoral, all
        )
    ''')
    
    # Admissions requirements
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admission_reqs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            department_id TEXT NOT NULL,
            program_type TEXT,  -- master, doctoral
            gpa_min REAL,
            toefl_min INTEGER,
            ielts_min REAL,
            jlpt_min TEXT,
            exam_type TEXT,  -- written, oral, both
            exam_date DATE,
            application_start DATE,
            application_end DATE,
            exam_fee INTEGER,
            notes TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

def add_sample_scholarships():
    """Add sample scholarship data"""
    conn = get_db()
    cursor = conn.cursor()
    
    scholarships = [
        {
            'name': 'MEXT Scholarship',
            'name_jp': '文部科学省奨学金',
            'provider': 'Japanese Government',
            'amount': '117,000-145,000 JPY/month + tuition',
            'coverage': 'tuition + living stipend + flight',
            'requirements': 'Passport holder, Under 35 years old, Bachelor degree for Masters',
            'deadline': '2026-02-15',
            'website': 'https://www.studyinjapan.go.jp/english/apply/boe.htm',
            'eligibility': 'all'
        },
        {
            'name': 'Tokyo Tech Scholarship',
            'name_jp': '東京工業大学奖学金',
            'provider': 'Tokyo Institute of Technology',
            'amount': 'Full or partial tuition exemption',
            'coverage': 'tuition',
            'requirements': 'Excellent academic performance',
            'deadline': '2026-03-31',
            'website': 'https://www.titech.ac.jp/english/admissions/scholarships',
            'eligibility': 'all'
        },
        {
            'name': 'JASSO Scholarship',
            'name_jp': '日本学生支援機構',
            'provider': 'JASSO',
            'amount': '48,000-83,000 JPY/month (loan-type)',
            'coverage': 'living expenses',
            'requirements': 'Demonstrated financial need, good academic standing',
            'deadline': '2026-04-15',
            'website': 'https://www.jasso.go.jp/',
            'eligibility': 'all'
        }
    ]
    
    cursor.executemany('''
        INSERT OR REPLACE INTO scholarships 
        (name, name_jp, provider, amount, coverage, requirements, deadline, website, eligibility)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', [(s['name'], s.get('name_jp'), s['provider'], s['amount'], 
           s['coverage'], s['requirements'], s['deadline'], s['website'], s['eligibility'])
          for s in scholarships])
    
    conn.commit()
    conn.close()
    print(f"Added {len(scholarships)} scholarships")

if __name__ == '__main__':
    init_db()
    add_sample_scholarships()
