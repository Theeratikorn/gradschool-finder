"""
Import lab data from JSON to SQLite database
"""
import json
from models import init_db, get_db

def import_labs():
    """Import labs from JSON to database"""
    
    # Load data from v1 JSON
    with open('../gradschool-finder/data/tokyo_tech_chemistry.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    conn = get_db()
    cursor = conn.cursor()
    
    # Import universities
    univ = data.get('universities', {})
    print(f"University: {univ.get('name')}")
    
    # Import labs
    labs = data.get('labs', [])
    print(f"Importing {len(labs)} labs...")
    
    for lab in labs:
        cursor.execute('''
            INSERT OR REPLACE INTO labs 
            (lab_id, name_jp, name_en, professor, department, department_id, 
             research_area, keywords, description, student_work, website, language)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            lab.get('id', ''),
            lab.get('name', ''),
            lab.get('name', ''),  # Use same for now
            lab.get('professor', ''),
            lab.get('department', ''),
            lab.get('department', '').lower().replace(' ', '_')[:50],
            lab.get('research_area', ''),
            ','.join(lab.get('keywords', [])),
            lab.get('description', ''),
            lab.get('student_work', ''),
            lab.get('website', ''),
            'english'  # All labs have English support
        ))
    
    conn.commit()
    print(f"Successfully imported {len(labs)} labs")
    
    # Verify
    cursor.execute('SELECT COUNT(*) FROM labs')
    count = cursor.fetchone()[0]
    print(f"Total labs in database: {count}")
    
    conn.close()

if __name__ == '__main__':
    init_db()
    import_labs()
