from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from flask_login import login_required
from app.models.publicaciones import Publicacion
from app.models.etiquetas import Etiqueta
from app import db

bp = Blueprint('publicacion', __name__, url_prefix='/Publicacion')


@bp.route('/')
@login_required
def index():
    data = Publicacion.query.all()
    return render_template('Publicaciones/index.html', data=data)


@bp.route('/js')
@login_required
def indexjs():
    data = Publicacion.query.all()
    result = [pub.to_dict() for pub in data]
    return jsonify(result)


@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    etiquetas = Etiqueta.query.all()
    if request.method == 'POST':
        titulo = request.form['titulo']
        contenido = request.form['contenido']
        usuario_id = request.form['usuario_id']
        etiqueta_ids = request.form.getlist('etiquetas')

        new_publicacion = Publicacion(
            titulo=titulo,
            contenido=contenido,
            usuario_id=usuario_id
        )

        if etiqueta_ids:
            new_publicacion.etiquetas = Etiqueta.query.filter(Etiqueta.id.in_(etiqueta_ids)).all()

        db.session.add(new_publicacion)
        db.session.commit()

        return redirect(url_for('publicacion.index'))

    return render_template('Publicaciones/add.html', etiquetas=etiquetas)


@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    publicacion = Publicacion.query.get_or_404(id)
    etiquetas = Etiqueta.query.all()

    if request.method == 'POST':
        publicacion.titulo = request.form['titulo']
        publicacion.contenido = request.form['contenido']
        publicacion.usuario_id = request.form['usuario_id']

        etiqueta_ids = request.form.getlist('etiquetas')
        publicacion.etiquetas = Etiqueta.query.filter(Etiqueta.id.in_(etiqueta_ids)).all() if etiqueta_ids else []

        db.session.commit()
        return redirect(url_for('publicacion.index'))

    return render_template('Publicaciones/edit.html', publicacion=publicacion, etiquetas=etiquetas)


@bp.route('/detail/<int:id>')
@login_required
def detail(id):
    publicacion = Publicacion.query.get_or_404(id)
    return render_template('Publicaciones/detail.html', publicacion=publicacion)


@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    publicacion = Publicacion.query.get_or_404(id)
    db.session.delete(publicacion)
    db.session.commit()
    return redirect(url_for('publicacion.index'))


@bp.route('/<int:id>/etiquetas')
@login_required
def ver_etiquetas(id):
    publicacion = Publicacion.query.get_or_404(id)
    return render_template('Publicaciones/see_tags.html', publicacion=publicacion)


@bp.route('/etiqueta/<int:etiqueta_id>')
@login_required
def by_etiqueta(etiqueta_id):
    etiqueta = Etiqueta.query.get_or_404(etiqueta_id)
    publicaciones = etiqueta.publicaciones
    return render_template('Publicaciones/by_etiqueta.html', etiqueta=etiqueta, publicaciones=publicaciones)