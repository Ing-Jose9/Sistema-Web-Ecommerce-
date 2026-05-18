from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import db, Producto, Pedido
import requests
import json

app = Flask(__name__)

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///restaurante.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# --- FUNCIONES DE APOYO ---
def enviar_a_telegram(mensaje):
    token = "8761626519:AAF--txF6of3ciF3xpEJ75VfSgTHME0isIc"  # <--- Pegue aquí lo que le dio BotFather
    chat_id = "8736690025"  # <--- Pegue aquí su ID (el número)
    url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={mensaje}&parse_mode=Markdown"
    try:
        requests.get(url)
    except Exception as e:
        print(f"Error enviando a Telegram: {e}")

# --- RUTAS ---

@app.route('/')
def index():
    productos = Producto.query.all()
    return render_template('index.html', productos=productos)

@app.route('/confirmar_pedido', methods=['POST'])
def confirmar_pedido():
    data = request.get_json()
    
    # 1. Guardar en Base de Datos para su registro personal
    nuevo_pedido = Pedido(
        cliente_nombre=data['nombre'],
        direccion=data['direccion'],
        total=data['total'],
        contenido_pedido=json.dumps(data['carrito'])
    )
    db.session.add(nuevo_pedido)
    db.session.commit()

    # 2. Preparar mensaje para el dueño (Telegram)
    texto = f"🔔 *NUEVO PEDIDO BIZSAGE*\n\n"
    texto += f"👤 *Cliente:* {data['nombre']}\n"
    texto += f"📍 *Dirección:* {data['direccion']}\n"
    texto += f"--------------------------\n"
    
    for item in data['carrito']:
        texto += f"• {item['nombre']} - ${item['precio']}\n"
    
    texto += f"--------------------------\n"
    texto += f"💰 *TOTAL: ${data['total']}*"

    # 3. Enviar notificación automática
    enviar_a_telegram(texto)

    return jsonify({"status": "success", "message": "Pedido procesado"})

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        descripcion = request.form.get('descripcion')
        precio = float(request.form.get('precio'))
        categoria = request.form.get('categoria')
        
        nuevo_producto = Producto(nombre=nombre, descripcion=descripcion, precio=precio, categoria=categoria)
        db.session.add(nuevo_producto)
        db.session.commit()
        return redirect(url_for('admin'))
    
    productos = Producto.query.all()
    return render_template('admin.html', productos=productos)

@app.route('/eliminar/<int:id>')
def eliminar(id):
    producto = Producto.query.get(id)
    if producto:
        db.session.delete(producto)
        db.session.commit()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)