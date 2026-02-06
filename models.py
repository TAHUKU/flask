from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    password = db.Column(db.String(80), nullable=False)
    # Relasi agar satu user punya banyak jadwal & tugas
    jadwal = db.relationship('Jadwal', backref='user', lazy=True)
    tugas = db.relationship('Tugas', backref='user', lazy=True)

class Jadwal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    matkul = db.Column(db.String(100), nullable=False)
    dosen = db.Column(db.String(100))
    hari = db.Column(db.String(20))
    waktu = db.Column(db.String(20))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

class Tugas(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    isi_tugas = db.Column(db.String(200), nullable=False)
    status = db.Column(db.Boolean, default=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)