from flask import Flask, render_template, request, redirect, url_for, session, flash
from modules import crypto, db_manager 

app = Flask(__name__)
app.secret_key = 'LABSKY_PATIENT_KEY'

# Inisialisasi Database
db_manager.init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    data_user_dummy = [1, "Pengunjung", "email@contoh.com"]
    return render_template('about.html', user=data_user_dummy)

@app.route('/service')
def service():
    return render_template('service.html')

@app.route('/team')
def team():
    return render_template('team.html')

@app.route('/appointment')
def appointment():
    return render_template('appoinment.html') 

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user' in session: return redirect(url_for('profile'))

    if request.method == 'POST':
        username = request.form['username']
        raw_password = request.form['password']
        key = request.form['key']

        input_cipher = crypto.encrypt(raw_password, key)
        user = db_manager.get_user(username)
        
        if user and input_cipher == user[1]: 
            session['user'] = username
            flash('Login berhasil.', 'success')
            return redirect(url_for('profile'))
        else:
            flash('Login gagal. Cek Username/Password/Key.', 'danger')

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'user' in session: return redirect(url_for('profile'))

    if request.method == 'POST':
        username = request.form['username']
        raw_password = request.form['password']
        key = request.form['key']

        raw_name = request.form['name']
        raw_complaint = request.form['complaint']
        raw_phone = request.form['phone']
        raw_email = request.form['email']

        # Enkripsi (Kecuali Nama & Username)
        cipher_pass = crypto.encrypt(raw_password, key)
        cipher_complaint = crypto.encrypt(raw_complaint, key)
        cipher_phone = crypto.encrypt(raw_phone, key)
        cipher_email = crypto.encrypt(raw_email, key)

        if db_manager.add_patient(username, cipher_pass, raw_name, cipher_complaint, cipher_phone, cipher_email):
            flash('Pendaftaran berhasil!', 'success')
            return redirect(url_for('login'))
        else:
            flash('Username sudah digunakan.', 'warning')

    return render_template('register.html')

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user' not in session: return redirect(url_for('login'))
    
    current_user = session['user']
    patient_data = db_manager.get_patient_details(current_user)
    
    decrypted_result = None
    if request.method == 'POST':
        ciphertext = request.form['ciphertext']
        key = request.form['key']
        try:
            decrypted_result = crypto.decrypt(ciphertext, key)
            flash('Berhasil didekripsi.', 'success')
        except:
            flash('Gagal dekripsi. Kunci salah.', 'danger')

    return render_template('profile.html', user=patient_data, result=decrypted_result)

# --- ROUTE EDIT PROFIL (SUDAH DI TEMPAT YANG BENAR) ---
@app.route('/edit', methods=['GET', 'POST'])
def edit_profile():
    if 'user' not in session: return redirect(url_for('login'))
    
    username = session['user']
    current_data = db_manager.get_patient_details(username)

    if request.method == 'POST':
        key = request.form['key'] 
        
        raw_password = request.form['password']
        raw_name = request.form['name'] 
        raw_complaint = request.form['complaint']
        raw_phone = request.form['phone']
        raw_email = request.form['email']
        
        # Enkripsi Ulang
        new_cipher_pass = crypto.encrypt(raw_password, key)
        new_cipher_complaint = crypto.encrypt(raw_complaint, key)
        new_cipher_phone = crypto.encrypt(raw_phone, key)
        new_cipher_email = crypto.encrypt(raw_email, key)
        
        if db_manager.update_patient(username, new_cipher_pass, raw_name, new_cipher_complaint, new_cipher_phone, new_cipher_email):
            flash('Profil berhasil diperbarui!', 'success')
            return redirect(url_for('profile'))
        else:
            flash('Gagal update.', 'danger')

    return render_template('edit_profile.html', user=current_data)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)