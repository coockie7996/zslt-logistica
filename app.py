import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Base de datos simulada de envíos
# Aquí es donde conectaremos una base de datos real (SQL, Firebase, etc.) en el futuro.
BASE_DE_DATOS_PEDIDOS = {
    "ZMG-1001": {
        "status": "En tránsito",
        "location": "Ruta ZMG, Jalisco",
        "estimated_delivery": "27 de Julio de 2026, 14:00 hrs"
    },
    "AUT-2002": {
        "status": "En sucursal destino",
        "location": "Autlán, Jalisco",
        "estimated_delivery": "28 de Julio de 2026, 09:30 hrs"
    },
    "MTY-3003": {
        "status": "Recolectado",
        "location": "Monterrey, Nuevo León",
        "estimated_delivery": "30 de Julio de 2026, 18:00 hrs"
    }
}

# Ruta principal: Sirve el archivo HTML
@app.route('/')
def home():
    # Flask busca automáticamente 'index.html' dentro de la carpeta 'templates'
    return render_template('index.html')

# Ruta de la API: Recibe la petición de rastreo desde JavaScript
@app.route('/api/track', methods=['POST'])
def track_order():
    # Obtener los datos JSON que envía el frontend
    data = request.get_json()
    
    # Extraer el ID de la orden y convertirlo a mayúsculas para evitar errores de tipeo
    order_id = data.get('order_id', '').strip().upper()

    # Buscar el pedido en nuestra base de datos simulada
    if order_id in BASE_DE_DATOS_PEDIDOS:
        return jsonify({
            "success": True,
            "data": BASE_DE_DATOS_PEDIDOS[order_id]
        })
    else:
        return jsonify({
            "success": False,
            "message": f"El código {order_id} no fue encontrado en nuestro sistema o aún no ha sido escaneado."
        })

if __name__ == '__main__':
    # Puerto dinámico asignado por la nube (Render) o 5000 por defecto para pruebas locales
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)