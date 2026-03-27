"""
GradMatch V2 - Global Graduate School Lab Finder
Professional job-board style interface for finding graduate school labs worldwide.
Supports Japan (Tokyo Tech, Osaka University), Korea (SNU, KAIST), and more to come.
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
import sqlite3
import hashlib
import secrets
from datetime import datetime
from models import get_db, init_db, add_sample_scholarships
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
app.config['JSON_SORT_KEYS'] = False
app.config['DEBUG'] = os.environ.get('FLASK_ENV') != 'production'

# Initialize database on startup
init_db()
add_sample_scholarships()

# ============= Helper Functions =============

def hash_password(password):
    """Simple password hashing"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, hashed):
    """Verify password"""
    return hashlib.sha256(password.encode()).hexdigest() == hashed

def get_current_user():
    """Get current logged in user"""
    if 'user_id' not in session:
        return None
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None

# ============= Auth Routes =============

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
        user = cursor.fetchone()
        conn.close()
        
        if user and verify_password(password, user['password_hash']):
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash('Welcome back!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        full_name = request.form.get('full_name', '')
        
        conn = get_db()
        cursor = conn.cursor()
        
        # Check if user exists
        cursor.execute('SELECT id FROM users WHERE email = ? OR username = ?', (email, username))
        if cursor.fetchone():
            conn.close()
            flash('Email or username already exists', 'error')
            return redirect(url_for('register'))
        
        # Create user
        password_hash = hash_password(password)
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, full_name)
            VALUES (?, ?, ?, ?)
        ''', (username, email, password_hash, full_name))
        
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        
        session['user_id'] = user_id
        session['username'] = username
        flash('Account created successfully!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'info')
    return redirect(url_for('index'))

# ============= Main Routes =============

@app.route('/')
def index():
    user = get_current_user()
    conn = get_db()
    
    # Get stats
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) as count FROM labs')
    total_labs = cursor.fetchone()['count']
    
    # Get recent labs
    cursor.execute('SELECT * FROM labs ORDER BY id LIMIT 6')
    recent_labs = [dict(row) for row in cursor.fetchall()]
    
    # Get all faculties
    cursor.execute('SELECT DISTINCT faculty FROM labs ORDER BY faculty')
    all_faculties = [row['faculty'] for row in cursor.fetchall()]
    
    # Get scholarships
    cursor.execute('SELECT * FROM scholarships ORDER BY deadline LIMIT 6')
    scholarships = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return render_template('index.html', 
                         user=user, 
                         total_labs=total_labs,
                         recent_labs=recent_labs,
                         all_faculties=all_faculties,
                         scholarships=scholarships)

@app.route('/dashboard')
def dashboard():
    user = get_current_user()
    if not user:
        return redirect(url_for('login'))
    
    conn = get_db()
    cursor = conn.cursor()
    
    # Get saved labs
    cursor.execute('''
        SELECT l.*, s.status as application_status, s.notes
        FROM saved_labs s
        JOIN labs l ON s.lab_id = l.id
        WHERE s.user_id = ?
        ORDER BY s.saved_at DESC
    ''', (user['id'],))
    saved_labs = [dict(row) for row in cursor.fetchall()]
    
    # Get applications
    cursor.execute('''
        SELECT a.*, l.name_en as lab_name
        FROM applications a
        JOIN labs l ON a.lab_id = l.id
        WHERE a.user_id = ?
        ORDER BY a.deadline ASC
    ''', (user['id'],))
    applications = [dict(row) for row in cursor.fetchall()]
    
    # Get all labs for comparison
    cursor.execute('SELECT * FROM labs ORDER BY research_area, name_en')
    all_labs = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return render_template('dashboard.html',
                         user=user,
                         saved_labs=saved_labs,
                         applications=applications,
                         all_labs=all_labs)

@app.route('/labs')
def labs():
    user = get_current_user()
    
    conn = get_db()
    cursor = conn.cursor()
    
    # Get filters
    faculty = request.args.get('faculty', '')
    area = request.args.get('area', '')
    dept = request.args.get('department', '')
    lang = request.args.get('language', '')
    search = request.args.get('search', '')
    
    # Build query
    query = 'SELECT * FROM labs WHERE 1=1'
    params = []
    
    if faculty:
        query += ' AND faculty = ?'
        params.append(faculty)
    
    if area:
        query += ' AND research_area = ?'
        params.append(area)
    
    if dept:
        query += ' AND department_id = ?'
        params.append(dept)
    
    if lang:
        query += ' AND language = ?'
        params.append(lang)
    
    if search:
        query += ' AND (name_en LIKE ? OR professor LIKE ? OR keywords LIKE ?)'
        search_term = f'%{search}%'
        params.extend([search_term, search_term, search_term])
    
    cursor.execute(query, params)
    labs = [dict(row) for row in cursor.fetchall()]
    
    # Get filter options
    cursor.execute('SELECT DISTINCT faculty FROM labs ORDER BY faculty')
    faculties = [row['faculty'] for row in cursor.fetchall()]
    
    cursor.execute('SELECT DISTINCT research_area FROM labs ORDER BY research_area')
    areas = [row['research_area'] for row in cursor.fetchall()]
    
    cursor.execute('SELECT DISTINCT department FROM labs ORDER BY department')
    departments = [row['department'] for row in cursor.fetchall()]
    
    conn.close()
    
    return render_template('labs.html',
                         user=user,
                         labs=labs,
                         faculties=faculties,
                         areas=areas,
                         departments=departments,
                         current_filters={'faculty': faculty, 'area': area, 'dept': dept, 'lang': lang, 'search': search})

@app.route('/lab/<int:lab_id>')
def lab_detail(lab_id):
    user = get_current_user()
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM labs WHERE id = ?', (lab_id,))
    lab = dict(cursor.fetchone())
    
    # Check if saved by user
    is_saved = False
    if user:
        cursor.execute('SELECT id FROM saved_labs WHERE user_id = ? AND lab_id = ?', 
                      (user['id'], lab_id))
        is_saved = cursor.fetchone() is not None
    
    # Get admission requirements for this department
    cursor.execute('SELECT * FROM admission_reqs WHERE department_id = ?', 
                  (lab.get('department_id'),))
    admission_reqs = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return render_template('lab_detail.html',
                         user=user,
                         lab=lab,
                         is_saved=is_saved,
                         admission_reqs=admission_reqs)

# ============= API Routes =============

@app.route('/api/save_lab/<int:lab_id>', methods=['POST'])
def api_save_lab(lab_id):
    user = get_current_user()
    if not user:
        return jsonify({'success': False, 'message': 'Please login first'})
    
    data = request.json or {}
    notes = data.get('notes', '')
    
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO saved_labs (user_id, lab_id, notes)
            VALUES (?, ?, ?)
        ''', (user['id'], lab_id, notes))
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False
    
    conn.close()
    
    return jsonify({'success': success})

@app.route('/api/unsave_lab/<int:lab_id>', methods=['POST'])
def api_unsave_lab(lab_id):
    user = get_current_user()
    if not user:
        return jsonify({'success': False})
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM saved_labs WHERE user_id = ? AND lab_id = ?', 
                  (user['id'], lab_id))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/match', methods=['POST'])
def api_match():
    data = request.json
    interests = data.get('interests', [])
    
    if isinstance(interests, str):
        interests = [i.strip() for i in interests.split(',')]
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM labs')
    all_labs = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    # Score each lab
    scored_labs = []
    for lab in all_labs:
        keywords = [k.lower() for k in (lab.get('keywords', '') or '').split(',')]
        score = 0
        for interest in interests:
            interest = interest.lower()
            for kw in keywords:
                if interest in kw or kw in interest:
                    score += 1
        
        if score > 0 or not interests:
            lab['match_score'] = score
            scored_labs.append(lab)
    
    scored_labs.sort(key=lambda x: x.get('match_score', 0), reverse=True)
    
    return jsonify({
        'matches': scored_labs[:20],
        'total': len(scored_labs)
    })

@app.route('/api/scholarships')
def api_scholarships():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM scholarships ORDER BY deadline')
    scholarships = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(scholarships)

@app.route('/api/update_profile', methods=['POST'])
def api_update_profile():
    user = get_current_user()
    if not user:
        return jsonify({'success': False})
    
    data = request.json
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE users SET
            full_name = ?,
            education_level = ?,
            gpa = ?,
            toefl_score = ?,
            ielts_score = ?,
            jlpt_level = ?,
            interests = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    ''', (
        data.get('full_name'),
        data.get('education_level'),
        data.get('gpa'),
        data.get('toefl_score'),
        data.get('ielts_score'),
        data.get('jlpt_level'),
        data.get('interests'),
        user['id']
    ))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/add_application', methods=['POST'])
def api_add_application():
    user = get_current_user()
    if not user:
        return jsonify({'success': False})
    
    data = request.json
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO applications 
        (user_id, lab_id, program_type, intake, schedule, status, deadline, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        user['id'],
        data.get('lab_id'),
        data.get('program_type'),
        data.get('intake'),
        data.get('schedule'),
        data.get('status', 'planning'),
        data.get('deadline'),
        data.get('notes')
    ))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

if __name__ == '__main__':
    # Create uploads directory
    os.makedirs('uploads', exist_ok=True)
    
    port = int(os.environ.get('PORT', 5001))
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)
