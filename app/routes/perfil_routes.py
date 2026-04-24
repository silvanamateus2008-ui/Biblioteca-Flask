from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from app.models.perfil import Perfil
from app import db

bp = Blueprint('perfil', __name__, url_prefix='/perfil')


@bp.route('/')
@login_required
def index():
    data = Perfil.query.all()
    return render_template('perfil/index.html', data=data)


@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        bio = request.form['bio']
        usuario_id = request.form['usuario_id']

        new_perfil = Perfil(
            bio=bio,
            usuario_id=usuario_id
        )

        db.session.add(new_perfil)
        db.session.commit()

        return redirect(url_for('perfil.index'))

    return render_template('perfil/add.html')


@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    perfil = Perfil.query.get_or_404(id)

    if request.method == 'POST':
        perfil.bio = request.form['bio']

        db.session.commit()
        return redirect(url_for('perfil.index'))

    return render_template('perfil/edit.html', perfil=perfil)


@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    perfil = Perfil.query.get_or_404(id)

    db.session.delete(perfil)
    db.session.commit()

    return redirect(url_for('perfil.index'))