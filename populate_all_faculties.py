"""
Populate database with all faculties data for Global universities.
Currently includes:
- Japan: Tokyo Institute of Technology (Tokyo Tech), Osaka University (大阪大学)
- More universities coming soon
"""
import sqlite3
import os
from datetime import datetime

DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'gradschool.db')

def get_db():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def add_faculty_column():
    """Add faculty column to labs table"""
    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute('ALTER TABLE labs ADD COLUMN faculty TEXT')
        conn.commit()
        print("Added faculty column")
    except sqlite3.OperationalError:
        pass  # Column already exists
    conn.close()

def populate_all_faculties():
    """Populate database with comprehensive faculty data"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Clear existing labs (keep users, applications, etc.)
    cursor.execute('DELETE FROM labs')
    cursor.execute('DELETE FROM scholarships')
    cursor.execute('DELETE FROM admission_reqs')
    conn.commit()
    
    all_labs = []
    
    # ============================================================
    # 1. ENGINEERING FACULTY
    # ============================================================
    engineering_labs = [
        # Mechanical Engineering
        {
            'lab_id': 'tamura-mech', 'name_jp': '田村研究室', 'name_en': 'Tamura Mechanical Engineering Lab',
            'professor': 'Prof. Hiroshi Tamura', 'department': 'Mechanical Engineering',
            'department_id': 'mechanical_engineering', 'faculty': 'Engineering',
            'research_area': 'Robotics and Control Systems',
            'keywords': 'robotics,control systems,mechatronics,automation,humanoid robots',
            'description': 'Advanced robotics research including humanoid robots, industrial automation, and human-robot interaction systems.',
            'student_work': 'Design and build robotic systems, programming PLCs and embedded controllers',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'S5',
            'email': 'tamura@mech.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'sato-machine', 'name_jp': '佐藤精密加工研究室', 'name_en': 'Sato Precision Manufacturing Lab',
            'professor': 'Prof. Kenji Sato', 'department': 'Mechanical Engineering',
            'department_id': 'mechanical_engineering', 'faculty': 'Engineering',
            'research_area': 'Precision Manufacturing',
            'keywords': 'CNC,machining,precision engineering,nanotechnology,micro-fabrication',
            'description': 'Ultra-precision machining and micro-fabrication technologies for next-generation manufacturing.',
            'student_work': 'Operating CNC machines, precision measurement, surface analysis',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'S3',
            'email': 'sato@mech.titech.ac.jp', 'language': 'both'
        },
        {
            'lab_id': 'kobayashi-thermal', 'name_jp': '小林熱工学研究室', 'name_en': 'Kobayashi Thermal Engineering Lab',
            'professor': 'Prof. Yuki Kobayashi', 'department': 'Mechanical Engineering',
            'department_id': 'mechanical_engineering', 'faculty': 'Engineering',
            'research_area': 'Thermal Engineering',
            'keywords': 'heat transfer,thermal management,energy conversion,cooling systems,turbines',
            'description': 'Research on heat transfer optimization, thermal management in electronics, and renewable energy systems.',
            'student_work': 'Thermal simulations, heat exchanger design, experimental heat transfer',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'S7',
            'email': 'kobayashi@mech.titech.ac.jp', 'language': 'english'
        },
        # Electrical Engineering
        {
            'lab_id': 'yamamoto-electrical', 'name_jp': '山本電気工学研究室', 'name_en': 'Yamamoto Electrical Systems Lab',
            'professor': 'Prof. Takashi Yamamoto', 'department': 'Electrical Engineering',
            'department_id': 'electrical_engineering', 'faculty': 'Engineering',
            'research_area': 'Power Systems and Smart Grids',
            'keywords': 'power systems,smart grid,renewable energy,electric vehicles,HVDC',
            'description': 'Next-generation power systems, smart grid technology, and integration of renewable energy sources.',
            'student_work': 'Power system analysis, grid simulation, renewable energy integration',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'E4',
            'email': 'yamamoto@ee.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'suzuki-semiconductor', 'name_jp': '鈴木半导体研究室', 'name_en': 'Suzuki Semiconductor Lab',
            'professor': 'Prof. Masahiko Suzuki', 'department': 'Electrical Engineering',
            'department_id': 'electrical_engineering', 'faculty': 'Engineering',
            'research_area': 'Semiconductor Devices',
            'keywords': 'semiconductors,transistors,integrated circuits,VLSI,nanodevices',
            'description': 'Research on advanced semiconductor devices, VLSI design, and nanoelectronic circuits.',
            'student_work': 'IC design, semiconductor fabrication, device simulation',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'E2',
            'email': 'suzuki@ee.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'watanabe-signal', 'name_jp': '渡邊信号処理研究室', 'name_en': 'Watanabe Signal Processing Lab',
            'professor': 'Prof. Rie Watanabe', 'department': 'Electrical Engineering',
            'department_id': 'electrical_engineering', 'faculty': 'Engineering',
            'research_area': 'Signal Processing and Communications',
            'keywords': 'signal processing,digital communications,wireless,MIMO,image processing',
            'description': 'Advanced signal processing algorithms, wireless communications, and machine learning for signal analysis.',
            'student_work': 'DSP programming, communication system design, algorithm development',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'E5',
            'email': 'watanabe@ee.titech.ac.jp', 'language': 'english'
        },
        # Computer Science
        {
            'lab_id': 'tanaka-ai', 'name_jp': '田中人工智能研究室', 'name_en': 'Tanaka AI and Machine Learning Lab',
            'professor': 'Prof. Yu Tanaka', 'department': 'Computer Science',
            'department_id': 'computer_science', 'faculty': 'Engineering',
            'research_area': 'Artificial Intelligence',
            'keywords': 'deep learning,machine learning,neural networks,computer vision,NLP',
            'description': 'Cutting-edge AI research including deep learning, natural language processing, and computer vision.',
            'student_work': 'Implementing neural networks, dataset creation, model training',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'G5',
            'email': 'tanaka@cs.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'ito-software', 'name_jp': '伊藤ソフトウェア研究室', 'name_en': 'Ito Software Engineering Lab',
            'professor': 'Prof. Hideki Ito', 'department': 'Computer Science',
            'department_id': 'computer_science', 'faculty': 'Engineering',
            'research_area': 'Software Engineering',
            'keywords': 'software engineering,distributed systems,cloud computing,microservices,DevOps',
            'description': 'Research on modern software architectures, distributed systems, and cloud-native applications.',
            'student_work': 'System design, cloud infrastructure, software testing',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'G3',
            'email': 'ito@cs.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'nakamura-security', 'name_jp': '中村セキュリティ研究室', 'name_en': 'Nakamura Cybersecurity Lab',
            'professor': 'Prof. Ken Nakamura', 'department': 'Computer Science',
            'department_id': 'computer_science', 'faculty': 'Engineering',
            'research_area': 'Cybersecurity',
            'keywords': 'cybersecurity,cryptography,network security,privacy,blockchain',
            'description': 'Information security research including cryptography, network security, and privacy-preserving technologies.',
            'student_work': 'Security audits, penetration testing, cryptographic protocol design',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'G7',
            'email': 'knakamura@cs.titech.ac.jp', 'language': 'english'
        },
        # Civil Engineering
        {
            'lab_id': 'kato-civil', 'name_jp': '加藤土木工学研究室', 'name_en': 'Kato Structural Engineering Lab',
            'professor': 'Prof. Shin Kato', 'department': 'Civil Engineering',
            'department_id': 'civil_engineering', 'faculty': 'Engineering',
            'research_area': 'Structural Engineering',
            'keywords': 'structural engineering,earthquake engineering,bridge design,finite element analysis',
            'description': 'Research on earthquake-resistant structures, seismic design, and advanced civil engineering materials.',
            'student_work': 'Structural analysis, earthquake simulation, material testing',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'C2',
            'email': 'kato@civil.titech.ac.jp', 'language': 'both'
        },
        {
            'lab_id': 'abe-transport', 'name_jp': '阿部交通工学研究室', 'name_en': 'Abe Transportation Engineering Lab',
            'professor': 'Prof. Hiroshi Abe', 'department': 'Civil Engineering',
            'department_id': 'civil_engineering', 'faculty': 'Engineering',
            'research_area': 'Transportation Engineering',
            'keywords': 'transportation,traffic engineering,urban planning,logistics,smart cities',
            'description': 'Sustainable transportation systems, traffic flow optimization, and smart city infrastructure.',
            'student_work': 'Traffic simulation, urban planning projects, data analysis',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'C4',
            'email': 'abe@civil.titech.ac.jp', 'language': 'english'
        },
        # Chemical Engineering
        {
            'lab_id': 'fujita-chemical', 'name_jp': '藤田化学工学研究室', 'name_en': 'Fujita Chemical Engineering Lab',
            'professor': 'Prof. Takao Fujita', 'department': 'Chemical Engineering',
            'department_id': 'chemical_engineering', 'faculty': 'Engineering',
            'research_area': 'Chemical Process Engineering',
            'keywords': 'chemical engineering,process design,reaction engineering,separation,plant design',
            'description': 'Development of efficient chemical processes, reactor design, and sustainable manufacturing technologies.',
            'student_work': 'Process simulation, reactor design, pilot plant operations',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'K3',
            'email': 'fujita@chemech.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(engineering_labs)
    
    # ============================================================
    # 2. SCIENCE FACULTY
    # ============================================================
    science_labs = [
        # Physics
        {
            'lab_id': 'takahashi-physics', 'name_jp': '高橋物理学研究室', 'name_en': 'Takahashi High Energy Physics Lab',
            'professor': 'Prof. Masahiro Takahashi', 'department': 'Physics',
            'department_id': 'physics', 'faculty': 'Science',
            'research_area': 'High Energy Physics',
            'keywords': 'particle physics,accelerators,CERN,quarks,Standard Model',
            'description': 'Research on fundamental particles and forces using particle accelerators and detector systems.',
            'student_work': 'Data analysis from particle collisions, detector development',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'S1',
            'email': 'takahashi@phys.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'nishida-condensed', 'name_jp': '西田物性物理学研究室', 'name_en': 'Nishida Condensed Matter Physics Lab',
            'professor': 'Prof. Koji Nishida', 'department': 'Physics',
            'department_id': 'physics', 'faculty': 'Science',
            'research_area': 'Condensed Matter Physics',
            'keywords': 'condensed matter,superconductivity,magnetism,quantum materials,topological insulators',
            'description': 'Investigation of quantum phenomena in solid materials including superconductivity and topological materials.',
            'student_work': 'Sample synthesis, measurements at low temperatures, theoretical modeling',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'S2',
            'email': 'nishida@phys.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'noguchi-optics', 'name_jp': '野口光学研究室', 'name_en': 'Noguchi Quantum Optics Lab',
            'professor': 'Prof. Akiko Noguchi', 'department': 'Physics',
            'department_id': 'physics', 'faculty': 'Science',
            'research_area': 'Quantum Optics',
            'keywords': 'quantum optics,laser physics,quantum computing,atomic physics,photonics',
            'description': 'Quantum optics research for quantum computing and communication technologies.',
            'student_work': 'Laser setup, quantum state preparation, entanglement experiments',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'S4',
            'email': 'noguchi@phys.titech.ac.jp', 'language': 'english'
        },
        # Biology
        {
            'lab_id': 'hayashi-molecular-bio', 'name_jp': '林分子生物学研究室', 'name_en': 'Hayashi Molecular Biology Lab',
            'professor': 'Prof. Akiko Hayashi', 'department': 'Biology',
            'department_id': 'biology', 'faculty': 'Science',
            'research_area': 'Molecular Biology',
            'keywords': 'molecular biology,genetics,DNA,RNA,gene expression',
            'description': 'Understanding molecular mechanisms of gene expression and cellular processes.',
            'student_work': 'Gene cloning, PCR, cell culture, protein expression',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'B2',
            'email': 'hayashi@bio.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'matsumoto-neuroscience', 'name_jp': '松本神経科学研究室', 'name_en': 'Matsumoto Neuroscience Lab',
            'professor': 'Prof. Hiroshi Matsumoto', 'department': 'Biology',
            'department_id': 'biology', 'faculty': 'Science',
            'research_area': 'Neuroscience',
            'keywords': 'neuroscience,brain,neurons,cognitive science,neuroimaging',
            'description': 'Research on brain function, neural circuits, and cognitive processes.',
            'student_work': 'Brain imaging analysis, electrophysiology, behavioral experiments',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'B4',
            'email': 'matsumoto@bio.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'tsukuba-microbiology', 'name_jp': '筑波微生物学研究室', 'name_en': 'Tsukuba Microbiology Lab',
            'professor': 'Prof. Yumi Tsukuba', 'department': 'Biology',
            'department_id': 'biology', 'faculty': 'Science',
            'research_area': 'Microbiology',
            'keywords': 'microbiology,bacteria,viruses,antibiotics,microbiome',
            'description': 'Study of microorganisms for biotechnology and medical applications.',
            'student_work': 'Bacterial culture, genome sequencing, antimicrobial testing',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'B6',
            'email': 'tsukuba@bio.titech.ac.jp', 'language': 'english'
        },
        # Mathematics
        {
            'lab_id': 'suzuki-math', 'name_jp': '鈴木数学研究室', 'name_en': 'Suzuki Pure Mathematics Lab',
            'professor': 'Prof. Ken Suzuki', 'department': 'Mathematics',
            'department_id': 'mathematics', 'faculty': 'Science',
            'research_area': 'Pure Mathematics',
            'keywords': 'algebra,number theory,geometry,topology,analysis',
            'description': 'Fundamental research in pure mathematics including algebra, topology, and number theory.',
            'student_work': 'Mathematical proofs, theoretical research, paper writing',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'M1',
            'email': 'ksuzuki@math.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'kobayashi-applied-math', 'name_jp': '小林応用数学研究室', 'name_en': 'Kobayashi Applied Mathematics Lab',
            'professor': 'Prof. Sakura Kobayashi', 'department': 'Mathematics',
            'department_id': 'mathematics', 'faculty': 'Science',
            'research_area': 'Applied Mathematics',
            'keywords': 'applied mathematics,numerical analysis,differential equations,modeling,computational math',
            'description': 'Mathematical modeling and computational methods for engineering and science applications.',
            'student_work': 'Numerical simulations, algorithm development, data analysis',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'M2',
            'email': 'skobayashi@math.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(science_labs)
    
    # ============================================================
    # 3. AGRICULTURE FACULTY
    # ============================================================
    agriculture_labs = [
        {
            'lab_id': 'uemura-agri', 'name_jp': '上村農学研究室', 'name_en': 'Uemura Agricultural Sciences Lab',
            'professor': 'Prof. Hiroshi Uemura', 'department': 'Agriculture',
            'department_id': 'agriculture', 'faculty': 'Agriculture',
            'research_area': 'Crop Science',
            'keywords': 'crop science,plant breeding,sustainable agriculture,yield improvement',
            'description': 'Research on crop improvement, sustainable agriculture, and food security.',
            'student_work': 'Plant cultivation, breeding experiments, field trials',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'A1',
            'email': 'uemura@agri.titech.ac.jp', 'language': 'both'
        },
        {
            'lab_id': 'ogawa-food', 'name_jp': '小川食品科学研究室', 'name_en': 'Ogawa Food Science Lab',
            'professor': 'Prof. Naomi Ogawa', 'department': 'Agriculture',
            'department_id': 'agriculture', 'faculty': 'Agriculture',
            'research_area': 'Food Science and Technology',
            'keywords': 'food science,nutrition,food safety,food processing,functional foods',
            'description': 'Research on food quality, safety, nutrition, and novel food processing technologies.',
            'student_work': 'Food analysis, product development, quality testing',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'A3',
            'email': 'nogawa@agri.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'saito-soil', 'name_jp': '斎藤土壤学研究室', 'name_en': 'Saito Soil Science Lab',
            'professor': 'Prof. Takeshi Saito', 'department': 'Agriculture',
            'department_id': 'agriculture', 'faculty': 'Agriculture',
            'research_area': 'Soil Science',
            'keywords': 'soil science,environmental science,sustainable farming,soil microbiology,fertilizers',
            'description': 'Study of soil properties, soil microbiology, and sustainable agricultural practices.',
            'student_work': 'Soil sampling, chemical analysis, microbiology studies',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'A5',
            'email': 'saito@agri.titech.ac.jp', 'language': 'both'
        },
        {
            'lab_id': 'kudo-animal', 'name_jp': '工藤畜産学研究室', 'name_en': 'Kudo Animal Science Lab',
            'professor': 'Prof. Ichiro Kudo', 'department': 'Agriculture',
            'department_id': 'agriculture', 'faculty': 'Agriculture',
            'research_area': 'Animal Science',
            'keywords': 'animal science,livestock,poultry,nutrition,breeding',
            'description': 'Research on animal production, nutrition, and breeding for sustainable livestock farming.',
            'student_work': 'Animal feeding trials, genetic analysis, product quality assessment',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'A7',
            'email': 'kudo@agri.titech.ac.jp', 'language': 'both'
        },
    ]
    all_labs.extend(agriculture_labs)
    
    # ============================================================
    # 4. MEDICINE FACULTY
    # ============================================================
    medicine_labs = [
        {
            'lab_id': 'nakamura-medical', 'name_jp': '中村医学研究室', 'name_en': 'Nakamura Medical Research Lab',
            'professor': 'Prof. Toshiaki Nakamura', 'department': 'Medicine',
            'department_id': 'medicine', 'faculty': 'Medicine',
            'research_area': 'Internal Medicine',
            'keywords': 'internal medicine,cardiology,oncology,clinical research,diagnostics',
            'description': 'Clinical and translational research in internal medicine with focus on cardiovascular and oncological diseases.',
            'student_work': 'Clinical data analysis, laboratory experiments, patient studies',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'H2',
            'email': 'nakamura@med.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'imai-neuro-med', 'name_jp': '今井脳神経医学研究室', 'name_en': 'Imai Neurology and Neurosurgery Lab',
            'professor': 'Prof. Ryoko Imai', 'department': 'Medicine',
            'department_id': 'medicine', 'faculty': 'Medicine',
            'research_area': 'Neurology',
            'keywords': 'neurology,neurosurgery,brain disorders,stroke,Alzheimer,brain imaging',
            'description': 'Research on neurological disorders, brain imaging, and novel therapeutic approaches.',
            'student_work': 'MRI analysis, clinical trials, neurophysiology studies',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'H4',
            'email': 'imai@med.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'ueda-public', 'name_jp': '植田公共卫生学研究室', 'name_en': 'Ueda Public Health Lab',
            'professor': 'Prof. Yoshiko Ueda', 'department': 'Medicine',
            'department_id': 'medicine', 'faculty': 'Medicine',
            'research_area': 'Public Health',
            'keywords': 'public health,epidemiology,global health,disease prevention,health policy',
            'description': 'Epidemiological research and public health interventions for disease prevention.',
            'student_work': 'Epidemiological surveys, statistical analysis, health policy research',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'H6',
            'email': 'ueda@med.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'takahashi-immunology', 'name_jp': '高橋免疫学研究室', 'name_en': 'Takahashi Immunology Lab',
            'professor': 'Prof. Mika Takahashi', 'department': 'Medicine',
            'department_id': 'medicine', 'faculty': 'Medicine',
            'research_area': 'Immunology',
            'keywords': 'immunology,immune system,autoimmune diseases,vaccines,immunotherapy',
            'description': 'Research on immune system function, autoimmune diseases, and vaccine development.',
            'student_work': 'Flow cytometry, antibody analysis, cell culture',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'H8',
            'email': 'mtakahashi@med.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(medicine_labs)
    
    # ============================================================
    # 5. PHARMACY FACULTY
    # ============================================================
    pharmacy_labs = [
        {
            'lab_id': 'yamashita-pharma', 'name_jp': '山下Pharmacology研究室', 'name_en': 'Yamashita Pharmacology Lab',
            'professor': 'Prof. Hiroyuki Yamashita', 'department': 'Pharmacy',
            'department_id': 'pharmacy', 'faculty': 'Pharmacy',
            'research_area': 'Pharmacology',
            'keywords': 'pharmacology,drug discovery,drug development,pharmacokinetics,therapeutics',
            'description': 'Research on drug discovery, pharmacokinetics, and development of novel therapeutic agents.',
            'student_work': 'Drug synthesis, in vitro assays, animal studies',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'P1',
            'email': 'hyamashita@pharm.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'kawasaki-medchem', 'name_jp': '川崎医薬化学研究室', 'name_en': 'Kawasaki Medicinal Chemistry Lab',
            'professor': 'Prof. Shinji Kawasaki', 'department': 'Pharmacy',
            'department_id': 'pharmacy', 'faculty': 'Pharmacy',
            'research_area': 'Medicinal Chemistry',
            'keywords': 'medicinal chemistry,drug design,synthesis,biochemistry,structure-activity',
            'description': 'Design and synthesis of novel pharmaceutical compounds using computational and synthetic methods.',
            'student_work': 'Compound synthesis, structure-activity relationship studies',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'P3',
            'email': 'kawasaki@pharm.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'watanabe-pharmaco', 'name_jp': '渡邊製薬学研究室', 'name_en': 'Watanabe Pharmaceutics Lab',
            'professor': 'Prof. Emiko Watanabe', 'department': 'Pharmacy',
            'department_id': 'pharmacy', 'faculty': 'Pharmacy',
            'research_area': 'Pharmaceutics',
            'keywords': 'pharmaceutics,drug delivery,nanoparticles,formulation,biopharmaceutics',
            'description': 'Development of advanced drug delivery systems including nanoparticles and targeted therapy.',
            'student_work': 'Formulation development, drug release studies, nanoparticle synthesis',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'P5',
            'email': 'ewatanabe@pharm.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(pharmacy_labs)
    
    # ============================================================
    # 6. DENTISTRY FACULTY
    # ============================================================
    dentistry_labs = [
        {
            'lab_id': 'aoki-dental', 'name_jp': '青木歯学研究室', 'name_en': 'Aoki Dental Research Lab',
            'professor': 'Prof. Koichi Aoki', 'department': 'Dentistry',
            'department_id': 'dentistry', 'faculty': 'Dentistry',
            'research_area': 'Oral Sciences',
            'keywords': 'dentistry,oral health,dental materials,periodontology,oral surgery',
            'description': 'Research on oral health, dental materials, and treatment of oral diseases.',
            'student_work': 'Dental material testing, clinical studies, tissue engineering',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'D1',
            'email': 'kaoki@dent.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'fujioka-ortho', 'name_jp': '藤岡 orthodontics研究室', 'name_en': 'Fujioka Orthodontics Lab',
            'professor': 'Prof. Tomoko Fujioka', 'department': 'Dentistry',
            'department_id': 'dentistry', 'faculty': 'Dentistry',
            'research_area': 'Orthodontics',
            'keywords': 'orthodontics,dental occlusion,tooth movement,orthodontic appliances,invisible braces',
            'description': 'Research on orthodontic treatment, tooth movement biology, and dental occlusion.',
            'student_work': '3D dental imaging, appliance design, treatment outcome analysis',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'D3',
            'email': 'fujioka@dent.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'maeda-oral-bio', 'name_jp': '前田口腔生物学研究室', 'name_en': 'Maeda Oral Biology Lab',
            'professor': 'Prof. Satoshi Maeda', 'department': 'Dentistry',
            'department_id': 'dentistry', 'faculty': 'Dentistry',
            'research_area': 'Oral Biology',
            'keywords': 'oral biology,dental stem cells,tissue engineering,regenerative medicine,tooth',
            'description': 'Research on oral tissue regeneration, dental stem cells, and regenerative dentistry.',
            'student_work': 'Stem cell culture, tissue engineering, biomaterials development',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'D5',
            'email': 'smaeda@dent.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(dentistry_labs)
    
    # ============================================================
    # 7. VETERINARY SCIENCE FACULTY
    # ============================================================
    vet_labs = [
        {
            'lab_id': 'endo-vet', 'name_jp': '遠藤獣医学研究室', 'name_en': 'Endo Veterinary Medicine Lab',
            'professor': 'Prof. Kenji Endo', 'department': 'Veterinary Science',
            'department_id': 'veterinary_science', 'faculty': 'Veterinary Science',
            'research_area': 'Veterinary Medicine',
            'keywords': 'veterinary medicine,animal health,livestock,zoonotic diseases,clinical practice',
            'description': 'Research on animal health, disease prevention, and treatment of domestic and wild animals.',
            'student_work': 'Animal examinations, diagnostic tests, clinical rotations',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'V1',
            'email': 'kendo@vet.titech.ac.jp', 'language': 'both'
        },
        {
            'lab_id': 'mori-wildlife', 'name_jp': '森野生動物学研究室', 'name_en': 'Mori Wildlife Conservation Lab',
            'professor': 'Prof. Yuko Mori', 'department': 'Veterinary Science',
            'department_id': 'veterinary_science', 'faculty': 'Veterinary Science',
            'research_area': 'Wildlife Science',
            'keywords': 'wildlife conservation,endangered species,ecology,conservation biology,zoos',
            'description': 'Research on wildlife conservation, endangered species protection, and ecosystem management.',
            'student_work': 'Field surveys, camera trapping, conservation planning',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'V3',
            'email': 'ymori@vet.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'honda-pathology', 'name_jp': '本田獣医病理学研究室', 'name_en': 'Honda Veterinary Pathology Lab',
            'professor': 'Prof. Takeshi Honda', 'department': 'Veterinary Science',
            'department_id': 'veterinary_science', 'faculty': 'Veterinary Science',
            'research_area': 'Veterinary Pathology',
            'keywords': 'veterinary pathology,histology,disease diagnosis,toxicology,necropsy',
            'description': 'Research on animal diseases through pathological examination and diagnostic investigation.',
            'student_work': 'Histopathology, necropsy, diagnostic pathology',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'V5',
            'email': 'thonda@vet.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(vet_labs)
    
    # ============================================================
    # 8. ECONOMICS & BUSINESS FACULTY
    # ============================================================
    econ_labs = [
        {
            'lab_id': 'harris-econ', 'name_jp': 'ハリス経済学研究室', 'name_en': 'Harris Economics Lab',
            'professor': 'Prof. Christopher Harris', 'department': 'Economics',
            'department_id': 'economics', 'faculty': 'Economics & Business',
            'research_area': 'Microeconomics',
            'keywords': 'microeconomics,game theory,market analysis,behavioral economics,decision making',
            'description': 'Research on individual decision-making, market dynamics, and economic behavior.',
            'student_work': 'Economic modeling, data analysis, research papers',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'EB1',
            'email': 'harris@econ.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'yoshida-finance', 'name_jp': '吉田Finance研究室', 'name_en': 'Yoshida Finance Lab',
            'professor': 'Prof. Haruto Yoshida', 'department': 'Economics',
            'department_id': 'economics', 'faculty': 'Economics & Business',
            'research_area': 'Finance',
            'keywords': 'finance,investment,risk management,corporate finance,financial markets',
            'description': 'Research on financial markets, investment strategies, and corporate finance.',
            'student_work': 'Financial analysis, portfolio management, market research',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'EB3',
            'email': 'hyoshida@econ.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'tanaka-management', 'name_jp': '田中経営学研究室', 'name_en': 'Tanaka Business Management Lab',
            'professor': 'Prof. Sakura Tanaka', 'department': 'Business Administration',
            'department_id': 'business_administration', 'faculty': 'Economics & Business',
            'research_area': 'Strategic Management',
            'keywords': 'strategic management,innovation,entrepreneurship,organizational behavior,MBA',
            'description': 'Research on corporate strategy, innovation management, and organizational leadership.',
            'student_work': 'Case studies, strategic planning, business plan development',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'EB5',
            'email': 'stanaka@biz.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'sasaki-marketing', 'name_jp': '佐々木マーケティング研究室', 'name_en': 'Sasaki Marketing Lab',
            'professor': 'Prof. Ken Sasaki', 'department': 'Business Administration',
            'department_id': 'business_administration', 'faculty': 'Economics & Business',
            'research_area': 'Marketing',
            'keywords': 'marketing,consumer behavior,branding,digital marketing,market research',
            'description': 'Research on consumer behavior, digital marketing strategies, and brand management.',
            'student_work': 'Market surveys, consumer research, digital campaigns',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'EB7',
            'email': 'ksasaki@biz.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'ando-accounting', 'name_jp': '安藤会計学研究室', 'name_en': 'Ando Accounting Lab',
            'professor': 'Prof. Yuki Ando', 'department': 'Business Administration',
            'department_id': 'business_administration', 'faculty': 'Economics & Business',
            'research_area': 'Accounting',
            'keywords': 'accounting,auditing,financial reporting,taxation,corporate governance',
            'description': 'Research on accounting standards, financial reporting, and corporate governance.',
            'student_work': 'Financial statement analysis, audit research, tax planning',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'EB9',
            'email': 'yando@biz.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(econ_labs)
    
    # ============================================================
    # 9. LAW FACULTY
    # ============================================================
    law_labs = [
        {
            'lab_id': 'kuroda-law', 'name_jp': '黒田法学研究室', 'name_en': 'Kuroda Law and Politics Lab',
            'professor': 'Prof. Takeshi Kuroda', 'department': 'Law',
            'department_id': 'law', 'faculty': 'Law',
            'research_area': 'Constitutional Law',
            'keywords': 'constitutional law,human rights,civil liberties,democracy,japanese law',
            'description': 'Research on Japanese constitutional law, human rights, and democratic governance.',
            'student_work': 'Legal research, case analysis, policy papers',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'L1',
            'email': 'kuroda@law.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'sakurai-international', 'name_jp': '櫻井国際法研究室', 'name_en': 'Sakurai International Law Lab',
            'professor': 'Prof. Yui Sakurai', 'department': 'Law',
            'department_id': 'law', 'faculty': 'Law',
            'research_area': 'International Law',
            'keywords': 'international law,trade law,human rights law,international relations,treaties',
            'description': 'Research on international trade law, human rights treaties, and global governance.',
            'student_work': 'Treaty analysis, case studies, research publications',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'L3',
            'email': 'ysakurai@law.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'nomura-ip', 'name_jp': '野村知的財産法研究室', 'name_en': 'Nomura Intellectual Property Law Lab',
            'professor': 'Prof. Hiroshi Nomura', 'department': 'Law',
            'department_id': 'law', 'faculty': 'Law',
            'research_area': 'Intellectual Property Law',
            'keywords': 'intellectual property,patents,copyright,trademark,technology law',
            'description': 'Research on IP protection for technology, patents, and innovation policy.',
            'student_work': 'Patent analysis, IP litigation research, technology transfer',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'L5',
            'email': 'hnomura@law.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'fujita-corporate-law', 'name_jp': '福田企業法研究室', 'name_en': 'Fujita Corporate Law Lab',
            'professor': 'Prof. Kaori Fujita', 'department': 'Law',
            'department_id': 'law', 'faculty': 'Law',
            'research_area': 'Corporate Law',
            'keywords': 'corporate law,securities law,M&A,governance,compliance',
            'description': 'Research on corporate governance, securities regulation, and business law.',
            'student_work': 'Case studies, regulatory analysis, due diligence',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'L7',
            'email': 'kfujita@law.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(law_labs)
    
    # ============================================================
    # 10. LITERATURE & LINGUISTICS FACULTY
    # ============================================================
    lit_labs = [
        {
            'lab_id': 'kawaguchi-linguistics', 'name_jp': '川口言語学研究室', 'name_en': 'Kawaguchi Linguistics Lab',
            'professor': 'Prof. Tomomi Kawaguchi', 'department': 'Linguistics',
            'department_id': 'linguistics', 'faculty': 'Literature & Linguistics',
            'research_area': 'Computational Linguistics',
            'keywords': 'computational linguistics,NLP,Natural Language Processing,corpus linguistics,AI',
            'description': 'Research on natural language processing, computational linguistics, and AI language understanding.',
            'student_work': 'Corpus building, NLP model development, linguistic annotation',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'H1',
            'email': 'kawaguchi@lit.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'fukuda-literature', 'name_jp': '福田文学研究室', 'name_en': 'Fukuda Comparative Literature Lab',
            'professor': 'Prof. Reiko Fukuda', 'department': 'Literature',
            'department_id': 'literature', 'faculty': 'Literature & Linguistics',
            'research_area': 'Comparative Literature',
            'keywords': 'comparative literature,japanese literature,translation,cultural studies,criticism',
            'description': 'Comparative study of Japanese and Western literature, translation studies, and cultural analysis.',
            'student_work': 'Literary analysis, translation projects, academic writing',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'H3',
            'email': 'rfukuda@lit.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'okazaki-cultural', 'name_jp': '岡崎文化研究研究室', 'name_en': 'Okazaki Cultural Studies Lab',
            'professor': 'Prof. Hiroshi Okazaki', 'department': 'Literature',
            'department_id': 'literature', 'faculty': 'Literature & Linguistics',
            'research_area': 'Cultural Studies',
            'keywords': 'cultural studies,japanese culture,media studies,anime,manga,popular culture',
            'description': 'Research on Japanese popular culture, media, anime, manga, and cross-cultural analysis.',
            'student_work': 'Media analysis, cultural criticism, research presentations',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'H5',
            'email': 'hokazaki@lit.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'kimura-japanese', 'name_jp': '木村日本語学研究室', 'name_en': 'Kimura Japanese Linguistics Lab',
            'professor': 'Prof. Noriko Kimura', 'department': 'Linguistics',
            'department_id': 'linguistics', 'faculty': 'Literature & Linguistics',
            'research_area': 'Japanese Linguistics',
            'keywords': 'japanese linguistics,grammar,semantics,pragmatics,language acquisition',
            'description': 'Research on Japanese language structure, acquisition, and sociolinguistic variation.',
            'student_work': 'Grammatical analysis, fieldwork, language documentation',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'H7',
            'email': 'nkimura@lit.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(lit_labs)
    
    # ============================================================
    # 11. EDUCATION FACULTY
    # ============================================================
    edu_labs = [
        {
            'lab_id': 'ishida-education', 'name_jp': '石田教育学研究室', 'name_en': 'Ishida Educational Psychology Lab',
            'professor': 'Prof. Masako Ishida', 'department': 'Education',
            'department_id': 'education', 'faculty': 'Education',
            'research_area': 'Educational Psychology',
            'keywords': 'educational psychology,learning, cognition,motivation,assessment',
            'description': 'Research on learning processes, cognitive development, and educational assessment methods.',
            'student_work': 'Experimental studies, assessment design, data analysis',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'ED1',
            'email': 'mishida@edu.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'nagoya-curriculum', 'name_jp': '名古屋 Curriculum Studies研究室', 'name_en': 'Nagoya Curriculum Studies Lab',
            'professor': 'Prof. Koji Nagoya', 'department': 'Education',
            'department_id': 'education', 'faculty': 'Education',
            'research_area': 'Curriculum Development',
            'keywords': 'curriculum,pedagogy,lesson study,teacher education,STEM education',
            'description': 'Research on curriculum design, teaching methods, and teacher professional development.',
            'student_work': 'Curriculum design, classroom observations, teacher training',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'ED3',
            'email': 'knagoya@edu.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'yamamura-language-ed', 'name_jp': '山村言語教育研究室', 'name_en': 'Yamamura Language Education Lab',
            'professor': 'Prof. Natsuki Yamamura', 'department': 'Education',
            'department_id': 'education', 'faculty': 'Education',
            'research_area': 'Language Education',
            'keywords': 'language education,TESOL,applied linguistics,EFL,language testing',
            'description': 'Research on second language acquisition, TESOL methodology, and language assessment.',
            'student_work': 'Language teaching practicum, textbook analysis, testing research',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'ED5',
            'email': 'nyamamura@edu.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'hirano-higher-ed', 'name_jp': '平野高等教育学研究室', 'name_en': 'Hirano Higher Education Lab',
            'professor': 'Prof. Tetsuya Hirano', 'department': 'Education',
            'department_id': 'education', 'faculty': 'Education',
            'research_area': 'Higher Education',
            'keywords': 'higher education,university management,student affairs,internationalization,policy',
            'description': 'Research on higher education policy, university governance, and internationalization.',
            'student_work': 'Policy analysis, institutional research, comparative studies',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'ED7',
            'email': 'thirano@edu.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(edu_labs)
    
    # ============================================================
    # 12. ENVIRONMENTAL STUDIES FACULTY
    # ============================================================
    env_labs = [
        {
            'lab_id': 'takahashi-env', 'name_jp': '高橋環境学研究研究室', 'name_en': 'Takahashi Environmental Science Lab',
            'professor': 'Prof. Satomi Takahashi', 'department': 'Environmental Studies',
            'department_id': 'environmental_studies', 'faculty': 'Environmental Studies',
            'research_area': 'Environmental Science',
            'keywords': 'environmental science,pollution,climate change,sustainability,ecosystems',
            'description': 'Research on environmental pollution, climate change impacts, and ecosystem sustainability.',
            'student_work': 'Environmental monitoring, GIS analysis, field surveys',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'EN1',
            'email': 'stakahashi@env.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'higashi-climate', 'name_jp': '東 climate change 研究室', 'name_en': 'Higashi Climate Change Lab',
            'professor': 'Prof. Ken Higashi', 'department': 'Environmental Studies',
            'department_id': 'environmental_studies', 'faculty': 'Environmental Studies',
            'research_area': 'Climate Science',
            'keywords': 'climate change,global warming,meteorology,carbon cycle,climate modeling',
            'description': 'Research on climate system modeling, carbon cycle, and climate change mitigation.',
            'student_work': 'Climate modeling, data analysis, scenario projections',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'EN3',
            'email': 'khigashi@env.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'park-sustainability', 'name_jp': '朴サステナビリティ学研究室', 'name_en': 'Park Sustainability Science Lab',
            'professor': 'Prof. Jun Park', 'department': 'Environmental Studies',
            'department_id': 'environmental_studies', 'faculty': 'Environmental Studies',
            'research_area': 'Sustainability Science',
            'keywords': 'sustainability,circular economy,renewable resources,life cycle assessment,sustainable development',
            'description': 'Research on sustainable systems, circular economy, and life cycle assessment methodologies.',
            'student_work': 'LCA analysis, sustainability metrics, case studies',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'EN5',
            'email': 'jpark@env.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'yamamoto-waste', 'name_jp': '山本 waste management 研究室', 'name_en': 'Yamamoto Waste Management Lab',
            'professor': 'Prof. Akiko Yamamoto', 'department': 'Environmental Studies',
            'department_id': 'environmental_studies', 'faculty': 'Environmental Studies',
            'research_area': 'Waste Management',
            'keywords': 'waste management,recycling,plastic pollution,marine debris,waste treatment',
            'description': 'Research on waste reduction, recycling technologies, and plastic pollution solutions.',
            'student_work': 'Waste auditing, recycling research, environmental monitoring',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'EN7',
            'email': 'ay yamamoto@env.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(env_labs)
    
    # ============================================================
    # 13. INFORMATION SCIENCE FACULTY
    # ============================================================
    info_labs = [
        {
            'lab_id': 'ito-information', 'name_jp': '伊藤情報科学研究室', 'name_en': 'Ito Information Science Lab',
            'professor': 'Prof. Shinji Ito', 'department': 'Information Science',
            'department_id': 'information_science', 'faculty': 'Information Science',
            'research_area': 'Information Theory',
            'keywords': 'information theory,coding theory,data compression,cryptography,communication',
            'description': 'Research on fundamental information theory, coding, and data compression algorithms.',
            'student_work': 'Algorithm development, theoretical analysis, coding implementation',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'I1',
            'email': 'sito@is.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'nakao-hci', 'name_jp': '中尾 HClab', 'name_en': 'Nakao Human-Computer Interaction Lab',
            'professor': 'Prof. Yuka Nakao', 'department': 'Information Science',
            'department_id': 'information_science', 'faculty': 'Information Science',
            'research_area': 'Human-Computer Interaction',
            'keywords': 'HCI,user experience,VR,AR,ubiquitous computing,wearables',
            'description': 'Research on user experience design, virtual reality, and next-generation interface technologies.',
            'student_work': 'UX research, prototyping, VR/AR development',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'I3',
            'email': 'ynakao@is.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'baba-bioinfo', 'name_jp': '馬場Bioinformatics研究室', 'name_en': 'Baba Bioinformatics Lab',
            'professor': 'Prof. Tsukasa Baba', 'department': 'Information Science',
            'department_id': 'information_science', 'faculty': 'Information Science',
            'research_area': 'Bioinformatics',
            'keywords': 'bioinformatics,computational biology,genomics,protein structure,machine learning',
            'description': 'Computational analysis of biological data, genome sequencing, and protein structure prediction.',
            'student_work': 'Genome analysis, machine learning for biology, database development',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'I5',
            'email': 'tbaba@is.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'chiba-robots', 'name_jp': '千葉知能ロボット研究室', 'name_en': 'Chiba Intelligent Robotics Lab',
            'professor': 'Prof. Dai Chiba', 'department': 'Information Science',
            'department_id': 'information_science', 'faculty': 'Information Science',
            'research_area': 'Intelligent Robotics',
            'keywords': 'robotics,autonomous vehicles,machine vision,reinforcement learning,deep learning',
            'description': 'Research on autonomous robots, self-driving systems, and intelligent control using deep learning.',
            'student_work': 'Robot programming, simulation, autonomous navigation',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'I7',
            'email': 'dchiba@is.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'ando-databases', 'name_jp': '安藤Database研究室', 'name_en': 'Ando Database Systems Lab',
            'professor': 'Prof. Taro Ando', 'department': 'Information Science',
            'department_id': 'information_science', 'faculty': 'Information Science',
            'research_area': 'Database Systems',
            'keywords': 'databases,big data,data mining,machine learning,data analytics',
            'description': 'Research on large-scale data management, data mining, and machine learning applications.',
            'student_work': 'Database design, data pipeline development, analytics projects',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'I9',
            'email': 'tando@is.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(info_labs)
    
    # ============================================================
    # 14. ARCHITECTURE FACULTY
    # ============================================================
    arch_labs = [
        {
            'lab_id': 'kawai-architecture', 'name_jp': '河合建築設計研究室', 'name_en': 'Kawai Architectural Design Lab',
            'professor': 'Prof. Fumio Kawai', 'department': 'Architecture',
            'department_id': 'architecture', 'faculty': 'Architecture',
            'research_area': 'Architectural Design',
            'keywords': 'architectural design,sustainable architecture,japanese architecture,urban design,BIM',
            'description': 'Creative architectural design with focus on sustainability, Japanese aesthetics, and urban integration.',
            'student_work': 'Design projects, BIM modeling, architectural drawings',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'AR1',
            'email': 'fkawai@arch.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'morimoto-structure', 'name_jp': '森本建築構造研究室', 'name_en': 'Morimoto Building Structures Lab',
            'professor': 'Prof. Hideaki Morimoto', 'department': 'Architecture',
            'department_id': 'architecture', 'faculty': 'Architecture',
            'research_area': 'Building Structures',
            'keywords': 'building structures,earthquake engineering,steel structures,seismic design,tall buildings',
            'description': 'Research on earthquake-resistant building design, structural health monitoring, and advanced construction.',
            'student_work': 'Structural analysis, seismic testing, building code research',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'AR3',
            'email': 'hmorimoto@arch.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'shibata-urban', 'name_jp': '柴田都市計画研究室', 'name_en': 'Shibata Urban Planning Lab',
            'professor': 'Prof. Mika Shibata', 'department': 'Architecture',
            'department_id': 'architecture', 'faculty': 'Architecture',
            'research_area': 'Urban Planning',
            'keywords': 'urban planning,smart cities,land use,transportation planning,sustainable cities',
            'description': 'Research on urban development strategies, smart city planning, and sustainable urban environments.',
            'student_work': 'Urban analysis, GIS mapping, planning proposals',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'AR5',
            'email': 'mshibata@arch.titech.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'miura-housing', 'name_jp': '三浦建築環境研究室', 'name_en': 'Miura Architectural Environment Lab',
            'professor': 'Prof. Akemi Miura', 'department': 'Architecture',
            'department_id': 'architecture', 'faculty': 'Architecture',
            'research_area': 'Architectural Environment',
            'keywords': 'architectural environment,energy efficiency,passive design,HVAC,building performance',
            'description': 'Research on building energy performance, thermal comfort, and sustainable building systems.',
            'student_work': 'Energy simulations, thermal testing, HVAC design',
            'website': 'https://www.titech.ac.jp/english/', 'campus': 'Ookayama', 'building': 'AR7',
            'email': 'amiura@arch.titech.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(arch_labs)
    
    # ============================================================
    # OSAKA UNIVERSITY (大阪大学) - All Faculties
    # ============================================================
    
    # 1. Engineering Faculty
    osaka_eng_labs = [
        {
            'lab_id': 'osaka-yoshida-mech', 'name_jp': '吉田機械工学研究室', 'name_en': 'Yoshida Mechanical Engineering Lab',
            'professor': 'Prof. Kazuhiro Yoshida', 'department': 'Mechanical Engineering',
            'department_id': 'mechanical_engineering', 'faculty': 'Engineering',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Robotics and Biomechanics',
            'keywords': 'robotics,biomechanics,humanoid,medical robotics,rehabilitation',
            'description': 'Advanced robotics research including humanoid robots, medical robotics, and rehabilitation engineering.',
            'student_work': 'Robot design, control systems, human-robot interaction',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Eng-B1',
            'email': 'yoshida@mech.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-nakamura-materials', 'name_jp': '中村材料科学研究室', 'name_en': 'Nakamura Materials Science Lab',
            'professor': 'Prof. Takeshi Nakamura', 'department': 'Materials Engineering',
            'department_id': 'materials_engineering', 'faculty': 'Engineering',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Advanced Materials',
            'keywords': 'materials science,nanomaterials,composites,metals,ceramics',
            'description': 'Research on advanced materials for aerospace, automotive, and energy applications.',
            'student_work': 'Materials synthesis, characterization, mechanical testing',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Eng-M1',
            'email': 'tnakamura@mat.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-saito-electrical', 'name_jp': '斎藤電気電子工学研究室', 'name_en': 'Saito Electrical and Electronic Engineering Lab',
            'professor': 'Prof. Hiroshi Saito', 'department': 'Electrical Engineering',
            'department_id': 'electrical_engineering', 'faculty': 'Engineering',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Power Electronics and Renewable Energy',
            'keywords': 'power electronics,renewable energy,solar cells,wind power,smart grid',
            'description': 'Research on power electronics, renewable energy systems, and smart grid technologies.',
            'student_work': 'Circuit design, power system analysis, renewable energy integration',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Eng-E1',
            'email': 'hsaito@ee.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-kato-civil', 'name_jp': '加藤土木工学研究室', 'name_en': 'Kato Civil and Environmental Engineering Lab',
            'professor': 'Prof. Shinji Kato', 'department': 'Civil Engineering',
            'department_id': 'civil_engineering', 'faculty': 'Engineering',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Structural and Environmental Engineering',
            'keywords': 'structural engineering,earthquake,environment,water resources,construction',
            'description': 'Research on earthquake-resistant structures, environmental engineering, and sustainable infrastructure.',
            'student_work': 'Structural analysis, environmental modeling, field investigations',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Eng-C1',
            'email': 'skato@civil.osa-ku.ac.jp', 'language': 'both'
        },
        {
            'lab_id': 'osaka-matsuda-chemical', 'name_jp': '松田化学工学研究室', 'name_en': 'Matsuda Chemical Engineering Lab',
            'professor': 'Prof. Kenji Matsuda', 'department': 'Chemical Engineering',
            'department_id': 'chemical_engineering', 'faculty': 'Engineering',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Chemical Process Engineering',
            'keywords': 'chemical engineering,process design,catalysis,polymer,bioprocess',
            'description': 'Research on chemical process optimization, catalysis, and sustainable manufacturing.',
            'student_work': 'Process simulation, catalyst development, pilot plant operations',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Eng-K1',
            'email': 'kmatsuda@chemeng.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-tanaka-computer', 'name_jp': '田中コンピュータサイエンス研究室', 'name_en': 'Tanaka Computer Science Lab',
            'professor': 'Prof. Yu Tanaka', 'department': 'Computer Science',
            'department_id': 'computer_science', 'faculty': 'Engineering',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Artificial Intelligence and Data Science',
            'keywords': 'AI,machine learning,deep learning,data science,big data',
            'description': 'Cutting-edge research in AI, machine learning, data mining, and intelligent systems.',
            'student_work': 'Neural network development, data analysis, algorithm implementation',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Eng-CS1',
            'email': 'ytanaka@cs.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_eng_labs)
    
    # 2. Science Faculty
    osaka_science_labs = [
        {
            'lab_id': 'osaka-suzuki-physics', 'name_jp': '鈴木物理学研究室', 'name_en': 'Suzuki Physics Lab',
            'professor': 'Prof. Masahiro Suzuki', 'department': 'Physics',
            'department_id': 'physics', 'faculty': 'Science',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Condensed Matter Physics',
            'keywords': 'condensed matter,superconductivity,magnetism,quantum materials,semiconductors',
            'description': 'Research on quantum materials, superconductivity, and advanced semiconductor devices.',
            'student_work': 'Crystal growth, spectroscopy, low-temperature measurements',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Sci-P1',
            'email': 'msuzuki@phys.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-watanabe-chem', 'name_jp': '渡邊化学研究室', 'name_en': 'Watanabe Chemistry Lab',
            'professor': 'Prof. Rie Watanabe', 'department': 'Chemistry',
            'department_id': 'chemistry', 'faculty': 'Science',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Organic Chemistry and Catalysis',
            'keywords': 'organic chemistry,catalysis,organic synthesis,medicinal chemistry,green chemistry',
            'description': 'Research on organic synthesis, catalytic reactions, and sustainable chemistry.',
            'student_work': 'Organic synthesis, spectroscopic analysis, catalyst testing',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Sci-C1',
            'email': 'rwatanabe@chem.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-nakamura-bio', 'name_jp': '中村生物学研究室', 'name_en': 'Nakamura Biology Lab',
            'professor': 'Prof. Akiko Nakamura', 'department': 'Biology',
            'department_id': 'biology', 'faculty': 'Science',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Molecular Biology and Genetics',
            'keywords': 'molecular biology,genetics,DNA,RNA,gene expression,CRISPR',
            'description': 'Research on molecular mechanisms of gene expression and genetic engineering.',
            'student_work': 'Gene cloning, cell culture, genome editing',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Sci-B1',
            'email': 'anakamura@bio.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-kobayashi-math', 'name_jp': '小林数学研究室', 'name_en': 'Kobayashi Mathematics Lab',
            'professor': 'Prof. Sakura Kobayashi', 'department': 'Mathematics',
            'department_id': 'mathematics', 'faculty': 'Science',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Pure and Applied Mathematics',
            'keywords': 'algebra,geometry,analysis,topology,differential equations',
            'description': 'Research in pure mathematics including algebra, geometry, and mathematical physics.',
            'student_work': 'Mathematical proofs, theoretical research, paper writing',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Sci-M1',
            'email': 'skobayashi@math.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_science_labs)
    
    # 3. Medicine Faculty
    osaka_med_labs = [
        {
            'lab_id': 'osaka-takahashi-med', 'name_jp': '高橋医学研究室', 'name_en': 'Takahashi Medical Research Lab',
            'professor': 'Prof. Mika Takahashi', 'department': 'Medicine',
            'department_id': 'medicine', 'faculty': 'Medicine',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Internal Medicine and Medical Sciences',
            'keywords': 'internal medicine,oncology,cardiology,clinical research,regenerative medicine',
            'description': 'Clinical and translational research in internal medicine with focus on cancer and cardiovascular diseases.',
            'student_work': 'Clinical data analysis, laboratory experiments, medical imaging',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Med-M1',
            'email': 'mtakahashi@med.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-abe-health', 'name_jp': '阿部健康科学研究室', 'name_en': 'Abe Health Sciences Lab',
            'professor': 'Prof. Hiroshi Abe', 'department': 'Health Sciences',
            'department_id': 'health_sciences', 'faculty': 'Medicine',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Public Health and Epidemiology',
            'keywords': 'public health,epidemiology,global health,disease prevention,nutrition',
            'description': 'Research on public health, disease prevention, and global health issues.',
            'student_work': 'Epidemiological studies, statistical analysis, health surveys',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Med-H1',
            'email': 'habe@health.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_med_labs)
    
    # 4. Pharmacy Faculty
    osaka_pharmacy_labs = [
        {
            'lab_id': 'osaka-yamamoto-pharma', 'name_jp': '山本薬学研究室', 'name_en': 'Yamamoto Pharmaceutical Sciences Lab',
            'professor': 'Prof. Hiroyuki Yamamoto', 'department': 'Pharmaceutical Sciences',
            'department_id': 'pharmaceutical_sciences', 'faculty': 'Pharmacy',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Drug Discovery and Development',
            'keywords': 'drug discovery,pharmacology,medicinal chemistry,drug delivery,nanotechnology',
            'description': 'Research on novel drug discovery, drug delivery systems, and pharmaceutical development.',
            'student_work': 'Drug synthesis, pharmacological assays, formulation development',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Pharm-P1',
            'email': 'hyamamoto@pharm.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_pharmacy_labs)
    
    # 5. Agriculture Faculty
    osaka_agri_labs = [
        {
            'lab_id': 'osaka-ito-agri', 'name_jp': '伊藤農学研究室', 'name_en': 'Ito Agricultural Science Lab',
            'professor': 'Prof. Shinji Ito', 'department': 'Agricultural Science',
            'department_id': 'agricultural_science', 'faculty': 'Agriculture',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Sustainable Agriculture and Food Science',
            'keywords': 'agriculture,sustainable farming,food science,plant science,biotechnology',
            'description': 'Research on sustainable agriculture, food production, and agricultural biotechnology.',
            'student_work': 'Plant cultivation, food analysis, biotechnology experiments',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Agri-A1',
            'email': 'sito@agri.osa-ku.ac.jp', 'language': 'both'
        },
    ]
    all_labs.extend(osaka_agri_labs)
    
    # 6. Economics & Business Faculty
    osaka_econ_labs = [
        {
            'lab_id': 'osaka-fujita-econ', 'name_jp': '福田経済学研究室', 'name_en': 'Fujita Economics Lab',
            'professor': 'Prof. Kaori Fujita', 'department': 'Economics',
            'department_id': 'economics', 'faculty': 'Economics & Business',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Microeconomics and Economic Policy',
            'keywords': 'economics,microeconomics,macroeconomics,economic policy,game theory',
            'description': 'Research on economic theory, policy analysis, and quantitative economics.',
            'student_work': 'Economic modeling, data analysis, policy research',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Econ-E1',
            'email': 'kfujita@econ.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-ono-business', 'name_jp': '小野経営学研究室', 'name_en': 'Ono Business Administration Lab',
            'professor': 'Prof. Yuki Ono', 'department': 'Business Administration',
            'department_id': 'business_administration', 'faculty': 'Economics & Business',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Strategic Management and Innovation',
            'keywords': 'business,strategy,innovation,entrepreneurship,marketing,management',
            'description': 'Research on corporate strategy, innovation management, and international business.',
            'student_work': 'Case studies, strategic analysis, business plan development',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Econ-B1',
            'email': 'yono@biz.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_econ_labs)
    
    # 7. Law Faculty
    osaka_law_labs = [
        {
            'lab_id': 'osaka-mori-law', 'name_jp': '森法学研究室', 'name_en': 'Mori Law and Political Science Lab',
            'professor': 'Prof. Takeshi Mori', 'department': 'Law and Political Science',
            'department_id': 'law_political_science', 'faculty': 'Law',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Constitutional Law and International Law',
            'keywords': 'law,constitutional law,international law,human rights,legal theory',
            'description': 'Research on constitutional law, international law, and legal frameworks for global governance.',
            'student_work': 'Legal research, case analysis, policy proposals',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Law-L1',
            'email': 'tmori@law.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_law_labs)
    
    # 8. Letters Faculty
    osaka_letters_labs = [
        {
            'lab_id': 'osaka-kim-literature', 'name_jp': '金文学研究室', 'name_en': 'Kim Comparative Literature Lab',
            'professor': 'Prof. Soo-Young Kim', 'department': 'Literature',
            'department_id': 'literature', 'faculty': 'Letters',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Comparative Literature and Cultural Studies',
            'keywords': 'literature,comparative literature,cultural studies,translation,japanese literature',
            'description': 'Comparative study of world literature, translation studies, and cross-cultural analysis.',
            'student_work': 'Literary analysis, translation projects, cultural research',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Let-L1',
            'email': 'sykim@lit.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-hayashi-linguistics', 'name_jp': '林言語学研究室', 'name_en': 'Hayashi Linguistics Lab',
            'professor': 'Prof. Akemi Hayashi', 'department': 'Linguistics',
            'department_id': 'linguistics', 'faculty': 'Letters',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Computational Linguistics and Language Acquisition',
            'keywords': 'linguistics,computational linguistics,NLP,language acquisition,corpus linguistics',
            'description': 'Research on language structure, natural language processing, and second language acquisition.',
            'student_work': 'Corpus building, NLP development, language experiments',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Let-L2',
            'email': 'ahayashi@ling.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-yamamoto-history', 'name_jp': '山本歴史学研究室', 'name_en': 'Yamamoto History Lab',
            'professor': 'Prof. Ken Yamamoto', 'department': 'History',
            'department_id': 'history', 'faculty': 'Letters',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Japanese History and Historiography',
            'keywords': 'history,japanese history,asian history,historiography,cultural history',
            'description': 'Research on Japanese and East Asian history with emphasis on cultural and social history.',
            'student_work': 'Historical research, archival work, academic writing',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Let-H1',
            'email': 'kyamamoto@hist.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_letters_labs)
    
    # 9. Human Sciences Faculty
    osaka_human_labs = [
        {
            'lab_id': 'osaka-ishida-edu', 'name_jp': '石田教育学研究室', 'name_en': 'Ishida Education Lab',
            'professor': 'Prof. Masako Ishida', 'department': 'Education',
            'department_id': 'education', 'faculty': 'Human Sciences',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Educational Psychology and Pedagogy',
            'keywords': 'education,educational psychology,pedagogy,learning,assessment',
            'description': 'Research on learning processes, educational psychology, and teaching methodologies.',
            'student_work': 'Educational research, assessment design, classroom studies',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Hum-E1',
            'email': 'mishida@edu.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-sato-psycho', 'name_jp': '佐藤心理学研究室', 'name_en': 'Sato Psychology Lab',
            'professor': 'Prof. Yuki Sato', 'department': 'Psychology',
            'department_id': 'psychology', 'faculty': 'Human Sciences',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Cognitive Psychology and Neuroscience',
            'keywords': 'psychology,cognitive psychology,neuroscience,behavior,perception',
            'description': 'Research on cognitive processes, brain function, and behavioral neuroscience.',
            'student_work': 'Psychological experiments, brain imaging analysis, cognitive testing',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Hum-P1',
            'email': 'ysato@psy.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-kato-socio', 'name_jp': '加藤社会学研究室', 'name_en': 'Kato Sociology Lab',
            'professor': 'Prof. Rie Kato', 'department': 'Sociology',
            'department_id': 'sociology', 'faculty': 'Human Sciences',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Social Theory and Contemporary Society',
            'keywords': 'sociology,social theory,gender studies,social inequality,cultural studies',
            'description': 'Research on social structures, cultural phenomena, and contemporary social issues.',
            'student_work': 'Social research, qualitative analysis, field work',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Toyonaka', 'building': 'Hum-S1',
            'email': 'rkato@soc.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_human_labs)
    
    # 10. Information Science Faculty
    osaka_info_labs = [
        {
            'lab_id': 'osaka-matsumoto-info', 'name_jp': '松本情報科学研究室', 'name_en': 'Matsumoto Information Science Lab',
            'professor': 'Prof. Hiroshi Matsumoto', 'department': 'Computer Science',
            'department_id': 'computer_science', 'faculty': 'Information Science',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Software Engineering and Distributed Systems',
            'keywords': 'software engineering,distributed systems,cloud computing,big data,networks',
            'description': 'Research on software architecture, distributed computing, and large-scale data processing.',
            'student_work': 'System design, cloud infrastructure, distributed algorithms',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Info-CS1',
            'email': 'hmatsumoto@info.osa-ku.ac.jp', 'language': 'english'
        },
        {
            'lab_id': 'osaka-tanaka-data', 'name_jp': '田中データサイエンス研究室', 'name_en': 'Tanaka Data Science Lab',
            'professor': 'Prof. Sakura Tanaka', 'department': 'Data Science',
            'department_id': 'data_science', 'faculty': 'Information Science',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Machine Learning and Statistical Data Analysis',
            'keywords': 'data science,machine learning,statistics,deep learning,AI',
            'description': 'Research on machine learning algorithms, statistical modeling, and AI applications.',
            'student_work': 'ML model development, data analysis, statistical modeling',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'Info-DS1',
            'email': 'stanaka@data.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_info_labs)
    
    # 11. Engineering Science Faculty
    osaka_engsci_labs = [
        {
            'lab_id': 'osaka-nakamura-engsci', 'name_jp': '中村 Engineering Science 研究室', 'name_en': 'Nakamura Engineering Science Lab',
            'professor': 'Prof. Ken Nakamura', 'department': 'Engineering Science',
            'department_id': 'engineering_science', 'faculty': 'Engineering Science',
            'university': 'Osaka University', 'country': 'Japan',
            'research_area': 'Advanced Materials and Nanotechnology',
            'keywords': 'nanotechnology,nanomaterials,quantum science,advanced materials,microelectronics',
            'description': 'Research on cutting-edge nanotechnology, quantum materials, and next-generation devices.',
            'student_work': 'Nanofabrication, quantum device development, materials characterization',
            'website': 'https://www.osaka-u.ac.jp/english/', 'campus': 'Suita', 'building': 'ES-N1',
            'email': 'knakamura@engsci.osa-ku.ac.jp', 'language': 'english'
        },
    ]
    all_labs.extend(osaka_engsci_labs)
    
    # ============================================================
    # Insert all labs
    # ============================================================
    for lab in all_labs:
        cursor.execute('''
            INSERT INTO labs 
            (lab_id, name_jp, name_en, professor, department, department_id, faculty,
             university, country, research_area, keywords, description, student_work, 
             website, campus, building, email, language)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            lab['lab_id'], lab['name_jp'], lab['name_en'], lab['professor'],
            lab['department'], lab['department_id'], lab['faculty'],
            lab.get('university', 'Tokyo Institute of Technology'),
            lab.get('country', 'Japan'),
            lab['research_area'], lab['keywords'], lab['description'],
            lab['student_work'], lab['website'], lab.get('campus'),
            lab.get('building'), lab.get('email'), lab['language']
        ))
    
    conn.commit()
    print(f"Inserted {len(all_labs)} labs across all faculties")
    
    # ============================================================
    # Add comprehensive scholarships
    # ============================================================
    scholarships = [
        # MEXT and Government
        {
            'name': 'MEXT Scholarship (Research Student)', 'name_jp': '文部科学省奨学金',
            'provider': 'Japanese Government (MEXT)', 'amount': '117,000-145,000 JPY/month + tuition',
            'coverage': 'tuition + living stipend + flight', 'eligibility': 'all',
            'requirements': 'Under 35 years old, Bachelor degree, TOEFL 80+/IELTS 6.0+, Japanese N2 recommended',
            'deadline': '2026-02-15', 'website': 'https://www.studyinjapan.go.jp/english/apply/boe.htm'
        },
        {
            'name': 'MEXT Young Leaders Program', 'name_jp': '文部科学省若手リーダー奖学金',
            'provider': 'Japanese Government (MEXT)', 'amount': 'Full scholarship + 242,000 JPY/month',
            'coverage': 'tuition + living + flight', 'eligibility': 'master',
            'requirements': 'Under 40, leadership experience, TOEFL 100+/IELTS 7.0+',
            'deadline': '2026-01-31', 'website': 'https://www.studyinjapan.go.jp/english/apply/boe.htm'
        },
        # University-specific
        {
            'name': 'Tokyo Tech Scholarship (Full Exemption)', 'name_jp': '東京工業大学全额免除奖学金',
            'provider': 'Tokyo Institute of Technology', 'amount': 'Full tuition exemption',
            'coverage': 'tuition', 'eligibility': 'all',
            'requirements': 'Excellent academic performance, recommendation letter',
            'deadline': '2026-03-31', 'website': 'https://www.titech.ac.jp/english/admissions/scholarships'
        },
        {
            'name': 'Tokyo Tech Honors Scholarship', 'name_jp': '東京工業大学特待学金',
            'provider': 'Tokyo Institute of Technology', 'amount': '50,000-100,000 JPY/month',
            'coverage': 'living expenses', 'eligibility': 'master',
            'requirements': 'Outstanding research plan, GPA 3.5+',
            'deadline': '2026-04-15', 'website': 'https://www.titech.ac.jp/english/admissions/scholarships'
        },
        {
            'name': 'JASSO Student Exchange Scholarship', 'name_jp': 'JASSO学生交换奖学金',
            'provider': 'Japan Student Services Organization', 'amount': '80,000 JPY/month',
            'coverage': 'living expenses', 'eligibility': 'all',
            'requirements': 'Exchange student status, financial need',
            'deadline': '2026-03-01', 'website': 'https://www.jasso.go.jp/'
        },
        {
            'name': 'University of Tokyo Graduate Scholarship', 'name_jp': '東京大学 Graduate Scholarship',
            'provider': 'University of Tokyo', 'amount': '150,000 JPY/month + tuition',
            'coverage': 'tuition + living', 'eligibility': 'all',
            'requirements': 'Excellent academic record, research proposal',
            'deadline': '2026-01-15', 'website': 'https://www.u-tokyo.ac.jp/'
        },
        {
            'name': 'Kyoto University Scholarship', 'name_jp': '京都大学奖学金',
            'provider': 'Kyoto University', 'amount': 'Full or partial support',
            'coverage': 'tuition + living', 'eligibility': 'all',
            'requirements': 'Outstanding research, Japanese proficiency',
            'deadline': '2026-02-01', 'website': 'https://www.kyoto-u.ac.jp/'
        },
        {
            'name': 'Tohoku University Scholarship', 'name_jp': '東北大学奖学金',
            'provider': 'Tohoku University', 'amount': '100,000-200,000 JPY/month',
            'coverage': 'living expenses', 'eligibility': 'all',
            'requirements': 'Strong academic background, research plan',
            'deadline': '2026-03-15', 'website': 'https://www.tohoku.ac.jp/'
        },
        {
            'name': 'Osaka University Scholarship', 'name_jp': '大阪大学奖学金',
            'provider': 'Osaka University', 'amount': 'Full tuition + 100,000 JPY/month',
            'coverage': 'tuition + living', 'eligibility': 'all',
            'requirements': 'GPA 3.5+, Japanese N2 or English proficiency',
            'deadline': '2026-02-28', 'website': 'https://www.osaka-u.ac.jp/'
        },
        # Private/Foundation scholarships
        {
            'name': 'Honjo International Scholarship', 'name_jp': '本庄国際奖学金',
            'provider': 'Honjo International Foundation', 'amount': '200,000 JPY/month',
            'coverage': 'living expenses', 'eligibility': 'doctoral',
            'requirements': 'Under 40, outstanding research, postdoc offer required',
            'deadline': '2026-05-31', 'website': 'https://www.honjo-f.or.jp/'
        },
        {
            'name': 'Iwakura Scholarship', 'name_jp': '岩倉奖学金',
            'provider': 'Iwasaki Scholarship Foundation', 'amount': '100,000 JPY/month',
            'coverage': 'living expenses', 'eligibility': 'master',
            'requirements': 'Social sciences/humanities focus, financial need',
            'deadline': '2026-04-30', 'website': 'https://www.iwasaki.ac.jp/'
        },
        {
            'name': 'Matsushita Scholarship', 'name_jp': '松下奖学金',
            'provider': 'Matsushita Foundation', 'amount': '150,000 JPY/month',
            'coverage': 'living expenses', 'eligibility': 'all',
            'requirements': 'Engineering/natural sciences focus, GPA 3.0+',
            'deadline': '2026-03-20', 'website': 'https://www.matsushita-fdn.jp/'
        },
        {
            'name': 'Yoshiya Taniguchi Scholarship', 'name_jp': '谷口吉弥奖学金',
            'provider': 'Taniguchi Foundation', 'amount': '100,000 JPY/month',
            'coverage': 'living expenses', 'eligibility': 'master',
            'requirements': 'Architecture/engineering focus',
            'deadline': '2026-04-01', 'website': 'https://www.taniguchi-fdn.or.jp/'
        },
        {
            'name': 'Inoue Young Researcher Award', 'name_jp': '井上若手研究者賞',
            'provider': 'Inoue Foundation', 'amount': '500,000-2,000,000 JPY',
            'coverage': 'research funding', 'eligibility': 'doctoral',
            'requirements': 'Outstanding research achievements',
            'deadline': '2026-06-30', 'website': 'https://www.inoue-foundation.jp/'
        },
        {
            'name': 'JGC-S Scholarship', 'name_jp': 'JGC-S奖学金',
            'provider': 'Japan Gas Corporation', 'amount': '60,000 JPY/month',
            'coverage': 'living expenses', 'eligibility': 'master',
            'requirements': 'Engineering/chemistry focus, Japanese N2+',
            'deadline': '2026-03-15', 'website': 'https://www.jgc.com/'
        },
    ]
    
    for sch in scholarships:
        cursor.execute('''
            INSERT INTO scholarships 
            (name, name_jp, provider, amount, coverage, requirements, deadline, website, eligibility)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            sch['name'], sch.get('name_jp'), sch['provider'], sch['amount'],
            sch['coverage'], sch['requirements'], sch['deadline'], sch['website'], sch['eligibility']
        ))
    
    conn.commit()
    print(f"Inserted {len(scholarships)} scholarships")
    
    # ============================================================
    # Add admission requirements for faculties
    # ============================================================
    admission_reqs = [
        {
            'department_id': 'engineering', 'program_type': 'master',
            'gpa_min': 3.0, 'toefl_min': 80, 'ielts_min': 6.0, 'jlpt_min': 'N2',
            'exam_type': 'written + oral', 'application_start': '2026-01-01', 'application_end': '2026-02-28',
            'exam_fee': 30000, 'notes': 'Engineering field requires GRE recommended'
        },
        {
            'department_id': 'science', 'program_type': 'master',
            'gpa_min': 3.2, 'toefl_min': 85, 'ielts_min': 6.5, 'jlpt_min': 'N2',
            'exam_type': 'written + oral', 'application_start': '2026-01-15', 'application_end': '2026-02-28',
            'exam_fee': 30000, 'notes': 'Physics/Chemistry may require GRE Subject'
        },
        {
            'department_id': 'medicine', 'program_type': 'doctoral',
            'gpa_min': 3.5, 'toefl_min': 90, 'ielts_min': 7.0, 'jlpt_min': 'N1',
            'exam_type': 'oral', 'application_start': '2026-04-01', 'application_end': '2026-05-31',
            'exam_fee': 50000, 'notes': 'Medical background required; clinical experience preferred'
        },
        {
            'department_id': 'economics_and_business', 'program_type': 'master',
            'gpa_min': 3.0, 'toefl_min': 90, 'ielts_min': 6.5, 'jlpt_min': 'N2',
            'exam_type': 'written + oral', 'application_start': '2025-12-01', 'application_end': '2026-02-15',
            'exam_fee': 30000, 'notes': 'GMAT recommended for business programs'
        },
        {
            'department_id': 'law', 'program_type': 'master',
            'gpa_min': 3.0, 'toefl_min': 85, 'ielts_min': 6.5, 'jlpt_min': 'N1',
            'exam_type': 'written + oral', 'application_start': '2026-01-01', 'application_end': '2026-02-28',
            'exam_fee': 35000, 'notes': 'Law background required; Japanese law exam may be required'
        },
        {
            'department_id': 'information_science', 'program_type': 'master',
            'gpa_min': 3.0, 'toefl_min': 80, 'ielts_min': 6.0, 'jlpt_min': None,
            'exam_type': 'written + oral', 'application_start': '2026-01-01', 'application_end': '2026-03-15',
            'exam_fee': 30000, 'notes': 'Many English-only programs available'
        },
        {
            'department_id': 'architecture', 'program_type': 'master',
            'gpa_min': 3.0, 'toefl_min': 80, 'ielts_min': 6.0, 'jlpt_min': 'N2',
            'exam_type': 'portfolio + oral', 'application_start': '2026-01-01', 'application_end': '2026-02-28',
            'exam_fee': 40000, 'notes': 'Portfolio submission required; design portfolio strongly recommended'
        },
        {
            'department_id': 'agriculture', 'program_type': 'master',
            'gpa_min': 2.8, 'toefl_min': 80, 'ielts_min': 6.0, 'jlpt_min': 'N2',
            'exam_type': 'written + oral', 'application_start': '2026-01-15', 'application_end': '2026-03-31',
            'exam_fee': 25000, 'notes': 'Field-specific knowledge tests'
        },
        {
            'department_id': 'pharmacy', 'program_type': 'doctoral',
            'gpa_min': 3.3, 'toefl_min': 85, 'ielts_min': 6.5, 'jlpt_min': 'N1',
            'exam_type': 'written + oral', 'application_start': '2026-04-01', 'application_end': '2026-05-31',
            'exam_fee': 50000, 'notes': 'Pharmacy/chemistry background required'
        },
        {
            'department_id': 'veterinary_science', 'program_type': 'doctoral',
            'gpa_min': 3.3, 'toefl_min': 85, 'ielts_min': 6.5, 'jlpt_min': 'N1',
            'exam_type': 'written + oral', 'application_start': '2026-04-01', 'application_end': '2026-05-31',
            'exam_fee': 45000, 'notes': 'Veterinary medicine background required'
        },
        {
            'department_id': 'literature_linguistics', 'program_type': 'master',
            'gpa_min': 3.2, 'toefl_min': 90, 'ielts_min': 7.0, 'jlpt_min': 'N1',
            'exam_type': 'written + oral', 'application_start': '2026-01-01', 'application_end': '2026-02-28',
            'exam_fee': 30000, 'notes': 'Japanese language proficiency essential'
        },
        {
            'department_id': 'education', 'program_type': 'master',
            'gpa_min': 3.0, 'toefl_min': 85, 'ielts_min': 6.5, 'jlpt_min': 'N2',
            'exam_type': 'oral', 'application_start': '2026-01-01', 'application_end': '2026-03-15',
            'exam_fee': 25000, 'notes': 'Research proposal required'
        },
        {
            'department_id': 'environmental_studies', 'program_type': 'master',
            'gpa_min': 3.0, 'toefl_min': 80, 'ielts_min': 6.0, 'jlpt_min': 'N2',
            'exam_type': 'written + oral', 'application_start': '2026-01-01', 'application_end': '2026-03-31',
            'exam_fee': 30000, 'notes': 'Interdisciplinary approach; field work included'
        },
    ]
    
    for req in admission_reqs:
        cursor.execute('''
            INSERT INTO admission_reqs 
            (department_id, program_type, gpa_min, toefl_min, ielts_min, jlpt_min, 
             exam_type, application_start, application_end, exam_fee, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            req['department_id'], req['program_type'], req['gpa_min'], req['toefl_min'],
            req['ielts_min'], req['jlpt_min'], req['exam_type'], req['application_start'],
            req['application_end'], req['exam_fee'], req['notes']
        ))
    
    conn.commit()
    print(f"Inserted {len(admission_reqs)} admission requirements")
    
    # Verify
    cursor.execute('SELECT COUNT(*) FROM labs')
    lab_count = cursor.fetchone()[0]
    cursor.execute('SELECT DISTINCT faculty FROM labs')
    faculties = [r[0] for r in cursor.fetchall()]
    print(f"\nTotal labs: {lab_count}")
    print(f"Faculties: {faculties}")
    
    conn.close()
    return len(all_labs)

if __name__ == '__main__':
    add_faculty_column()
    total = populate_all_faculties()
    print(f"\n✓ Populated {total} labs across all faculties!")
