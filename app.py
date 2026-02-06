from flask import Flask, render_template, redirect, url_for, flash, request
# Hapus SQLAlchemy dari import flask_sqlalchemy di sini karena kita pakai dari models
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Jadwal, Tugas

app = Flask(__name__)
app.config['SECRET_KEY'] = 'kunci-rahasia-anda'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

# Inisialisasi DB yang berasal dari models.py
db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login' 

# Membuat tabel secara otomatis saat aplikasi dijalankan
with app.app_context():
    db.create_all()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- ROUTES ---

@app.route('/')
def home():
    return render_template('homepage.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user_exists = User.query.filter_by(username=username).first()
        if user_exists:
            return "Username sudah ada!"

        hashed_pw = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = User(username=username, password=hashed_pw)
        
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            return "Login Gagal. Cek username/password!"

    return render_template('login.html')

@app.route('/dashboard', methods=['GET', 'POST']) # Tambahkan methods POST di sini!
@login_required
def dashboard():
    if request.method == 'POST':
        if 'tambah_jadwal' in request.form:
            new_jadwal = Jadwal(
                matkul=request.form.get('matkul'),
                dosen=request.form.get('dosen'),
                hari=request.form.get('hari'),
                waktu=request.form.get('waktu'),
                user_id=current_user.id 
            )
            db.session.add(new_jadwal)
            db.session.commit()
            return redirect(url_for('dashboard'))

        if 'tambah_tugas' in request.form:
            isi = request.form.get('isi_tugas')
            new_tugas = Tugas(isi_tugas=isi, user_id=current_user.id)
            db.session.add(new_tugas)
            db.session.commit()
            return redirect(url_for('dashboard'))

    user_jadwal = Jadwal.query.filter_by(user_id=current_user.id).all()
    user_tugas = Tugas.query.filter_by(user_id=current_user.id).all()
    
    return render_template('dashboard.html', jadwal=user_jadwal, tugas=user_tugas)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/hapus_jadwal/<int:id>')
@login_required
def hapus_jadwal(id):
    jadwal_yg_dihapus = Jadwal.query.get_or_404(id)
    
    # Pastikan jadwal ini milik user yang sedang login (keamanan)
    if jadwal_yg_dihapus.user_id == current_user.id:
        db.session.delete(jadwal_yg_dihapus)
        db.session.commit()
    
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)