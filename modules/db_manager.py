import mysql.connector

# Konfigurasi Database (Sesuaikan jika nama database beda)
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'rs_mutiara' 
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    try:
        conn = get_connection()
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS patients (
                username VARCHAR(50) PRIMARY KEY,
                password_cipher TEXT,
                name_real TEXT,
                complaint_cipher TEXT,
                phone_cipher TEXT,
                email_cipher TEXT
            )
        ''')
        conn.commit()
        print("✅ Database & Tabel MySQL siap digunakan!")
        c.close()
        conn.close()
    except mysql.connector.Error as err:
        print(f"❌ Error saat inisialisasi database: {err}")

def add_patient(username, password, name, complaint, phone, email):
    try:
        conn = get_connection()
        c = conn.cursor()
        sql = "INSERT INTO patients VALUES (%s, %s, %s, %s, %s, %s)"
        val = (username, password, name, complaint, phone, email)
        c.execute(sql, val)
        conn.commit()
        c.close()
        conn.close()
        return True
    except mysql.connector.IntegrityError:
        return False
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return False

def get_user(username):
    try:
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT username, password_cipher FROM patients WHERE username=%s", (username,))
        user = c.fetchone()
        c.close()
        conn.close()
        return user
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None

def get_patient_details(username):
    try:
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT * FROM patients WHERE username=%s", (username,))
        user = c.fetchone()
        c.close()
        conn.close()
        return user
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None

# --- FUNGSI UPDATE (SUDAH DIPERBAIKI SPASINYA) ---
def update_patient(username, password, name, complaint, phone, email):
    try:
        conn = get_connection()
        c = conn.cursor()
        
        sql = '''UPDATE patients 
                 SET password_cipher=%s, 
                     name_real=%s, 
                     complaint_cipher=%s, 
                     phone_cipher=%s, 
                     email_cipher=%s 
                 WHERE username=%s'''
                 
        val = (password, name, complaint, phone, email, username)
        
        c.execute(sql, val)
        conn.commit()
        
        c.close()
        conn.close()
        return True
    except mysql.connector.Error as err:
        print(f"Error Update: {err}")
        return False