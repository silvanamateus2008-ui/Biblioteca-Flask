
from flask_login import UserMixin
from app import db
import qrcode
from io import BytesIO
import base64
from datetime import datetime
import json
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    __tablename__ = 'users'  

    id         = db.Column(db.Integer, primary_key=True)
    nombre     = db.Column(db.String(100), nullable=False)
    email      = db.Column(db.String(150), nullable=False, unique=True)
    password_hash = db.Column(db.String(128), nullable=False)
    creado_en  = db.Column(db.DateTime, default=datetime.utcnow)
    

    perfil = db.relationship('Perfil', backref='user', uselist=False, cascade='all, delete-orphan')
    publicaciones = db.relationship('Publicacion', backref='user', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'email': self.email,
            'creado_en': self.creado_en.strftime('%Y-%m-%d %H:%M:%S') if self.creado_en else None
        }

    def generate_qr(self):
        data = json.dumps({
            'ID': self.id,
            'nombre': self.nombre,
            'email': self.email
        })

        qr = qrcode.make(data)
        buffer = BytesIO()
        qr.save(buffer, format='PNG')

        return base64.b64encode(buffer.getvalue()).decode('utf-8')

    def __repr__(self):
        return f'<User {self.nombre}>'