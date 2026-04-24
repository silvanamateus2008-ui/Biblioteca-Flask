from app import db

class Etiqueta(db.Model):
    __tablename__ = 'etiquetas'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    slug = db.Column(db.String(50), nullable=False)

    publicaciones = db.relationship(
        'Publicacion',
        secondary='publicaciones_etiquetas',
        back_populates='etiquetas'
    )

    def __init__(self, nombre, slug):
        self.nombre = nombre
        self.slug = slug

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'slug': self.slug
        }

