from flask import Blueprint, render_template, request, redirect, url_for, jsonify, send_file
from flask_login import login_required
from app.models.users import User   
from app.models.perfil import Perfil
from app import db
from io import BytesIO
import base64

bp = Blueprint('user', __name__, url_prefix='/User')

@bp.route('/')
@login_required
def index():
    data = User.query.all()
    return render_template('users/index.html', data=data)

@bp.route('/js')
@login_required
def indexjs():
    data = User.query.all()
    result = [user.to_dict() for user in data]
    return jsonify(result)

@bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email  = request.form['email']
        password = request.form['password']

        new_user = User(
            nombre=nombre,
            email=email
        )
        new_user.set_password(password)

        db.session.add(new_user)
        db.session.flush()  # To get the user id

        new_perfil = Perfil(
            bio='',  # Default empty bio
            usuario_id=new_user.id
        )

        db.session.add(new_perfil)
        db.session.commit()

        return redirect(url_for('user.index'))

    return render_template('users/add.html')

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    user = User.query.get_or_404(id)

    if request.method == 'POST':
        user.nombre = request.form['nombre']
        user.email  = request.form['email']

        db.session.commit()
        return redirect(url_for('user.index'))

    return render_template('users/edit.html', user=user)

@bp.route('/detail/<int:id>')
@login_required
def detail(id):
    user = User.query.get_or_404(id)
    return render_template('users/detail.html', user=user)

@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for('user.index'))

@bp.route('/qr/<int:id>')
@login_required
def generate_qr(id):
    user = User.query.get_or_404(id)
    qr_code_base64 = user.generate_qr()
    qr_code_img = base64.b64decode(qr_code_base64)
    return send_file(BytesIO(qr_code_img), mimetype='image/png')

@bp.route('/read_qr', methods=['POST'])
def read_qr():
    from pyzbar.pyzbar import decode
    from PIL import Image
    import json

    if 'qr_image' not in request.files:
        return "No se envió imagen", 400

    img = Image.open(request.files['qr_image'])
    decoded = decode(img)

    if not decoded:
        return "QR no válido", 400

    data = json.loads(decoded[0].data.decode('utf-8'))
    user_id = data.get('ID')

    user = User.query.get(user_id)
    if not user:
        return "Usuario no encontrado", 404

    return render_template('users/detail.html', user=user)