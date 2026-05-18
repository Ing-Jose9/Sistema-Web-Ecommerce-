from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(250))
    precio = db.Column(db.Float, nullable=False)
    categoria = db.Column(db.String(50))  # 'Comida', 'Bebida', 'Evento'
    imagen = db.Column(db.String(100), default='default.jpg')

class Pedido(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    cliente_nombre = db.Column(db.String(100), nullable=False)
    direccion = db.Column(db.String(250), nullable=False) # Nueva columna necesaria
    total = db.Column(db.Float, nullable=False)
    contenido_pedido = db.Column(db.Text, nullable=False) # Aquí guardamos la lista de lo que ordenó
    fecha = db.Column(db.DateTime, server_default=db.func.now())