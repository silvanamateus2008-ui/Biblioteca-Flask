from app import db

publicaciones_etiquetas = db.Table(
    'publicaciones_etiquetas',
    db.Column('publicacion_id', db.Integer, db.ForeignKey('publicaciones.id'), primary_key=True),
    db.Column('etiqueta_id', db.Integer, db.ForeignKey('etiquetas.id'), primary_key=True)
)

class Publicacion(db.Model):
    __tablename__ = 'publicaciones'

    id         = db.Column(db.Integer, primary_key=True)
    titulo     = db.Column(db.String(200), nullable=False)
    contenido  = db.Column(db.Text, nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    etiquetas = db.relationship(
        'Etiqueta',
        secondary=publicaciones_etiquetas,
        back_populates='publicaciones'
    )

    def to_dict(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'contenido': self.contenido,
            'usuario_id': self.usuario_id,
            'etiquetas': [et.nombre for et in self.etiquetas]
        }

    def __repr__(self):
        return f'<Publicacion {self.titulo}>'