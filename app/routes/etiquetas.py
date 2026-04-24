from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from flask_login import login_required
from app.models.etiquetas import Etiqueta
from app import db

bp = Blueprint('etiqueta', __name__, url_prefix='/Etiqueta')

@bp.route('/')
@login_required
def index():
    data = Etiqueta.query.all()
    return render_template('Etiquetas/index.html', data=data)

@bp.route('/js')
@login_required
def indexjs():
    data = Etiqueta.query.all()
    result = [etiqueta.to_dict() for etiqueta in data]
    return jsonify(result)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        nombre = request.form['nombre']
        slug   = request.form['slug']

        new_etiqueta = Etiqueta(
            nombre=nombre,
            slug=slug
        )

        db.session.add(new_etiqueta)
        db.session.commit()

        return redirect(url_for('etiqueta.index'))

    return render_template('Etiquetas/add.html')

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    etiqueta = Etiqueta.query.get_or_404(id)

    if request.method == 'POST':
        etiqueta.nombre = request.form['nombre']
        etiqueta.slug   = request.form['slug']

        db.session.commit()
        return redirect(url_for('etiqueta.index'))

    return render_template('Etiquetas/edit.html', etiqueta=etiqueta)

@bp.route('/detail/<int:id>')
@login_required
def detail(id):
    etiqueta = Etiqueta.query.get_or_404(id)
    return render_template('Etiquetas/detail.html', etiqueta=etiqueta)

@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    etiqueta = Etiqueta.query.get_or_404(id)
    db.session.delete(etiqueta)
    db.session.commit()
    return redirect(url_for('etiqueta.index'))