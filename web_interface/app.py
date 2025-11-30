"""
API Flask para el Bloom Filter
Proporciona endpoints REST para interactuar con el filtro
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='static', static_url_path='/static')
CORS(app)  # Permitir CORS para desarrollo

# Inicializar el Bloom Filter con parámetros por defecto
# m = tamaño en bits, k = número de funciones hash
# Para ~50,000 URLs con tasa de error ~1%: m = n * 10, k = 7
DEFAULT_M = 500000  # ~500,000 bits
DEFAULT_K = 7

# Intentar usar el código C++ real, si no está disponible usar Python
USE_CPP = True
bloom_filter = None

try:
    from cpp_bloom_wrapper import CppBloomFilter
    bloom_filter = CppBloomFilter(DEFAULT_M, DEFAULT_K)
    print("✅ Usando Bloom Filter C++ (código real del proyecto)")
except (ImportError, FileNotFoundError, RuntimeError) as e:
    print(f"⚠️  No se pudo cargar el Bloom Filter C++: {e}")
    print("📝 Usando implementación Python como fallback")
    USE_CPP = False
    from bloom_filter import BloomFilter
    bloom_filter = BloomFilter(DEFAULT_M, DEFAULT_K)

# Contador de URLs insertadas
urls_inserted = 0
queries_made = 0
positives_detected = 0


# ============================================
# RUTAS DE API (deben estar antes de catch-all)
# ============================================

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Obtener estadísticas del Bloom Filter"""
    stats = bloom_filter.get_stats()
    return jsonify({
        'bloom_filter': stats,
        'urls_inserted': urls_inserted,
        'queries_made': queries_made,
        'positives_detected': positives_detected
    })


@app.route('/api/insert', methods=['POST'])
def insert_url():
    """Insertar una URL en el Bloom Filter"""
    global urls_inserted
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({'error': 'URL requerida'}), 400
    
    url = data['url'].strip()
    if not url:
        return jsonify({'error': 'URL no puede estar vacía'}), 400
    
    bloom_filter.insert(url)
    urls_inserted += 1
    
    return jsonify({
        'message': 'URL insertada correctamente',
        'url': url,
        'stats': bloom_filter.get_stats()
    })


@app.route('/api/insert-batch', methods=['POST'])
def insert_batch():
    """Insertar múltiples URLs desde un archivo o lista"""
    global urls_inserted
    data = request.get_json()
    
    if not data or 'urls' not in data:
        return jsonify({'error': 'Lista de URLs requerida'}), 400
    
    urls = data['urls']
    if not isinstance(urls, list):
        return jsonify({'error': 'urls debe ser una lista'}), 400
    
    inserted = 0
    for url in urls:
        if url and url.strip():
            bloom_filter.insert(url.strip())
            inserted += 1
    
    urls_inserted += inserted
    
    return jsonify({
        'message': f'{inserted} URLs insertadas correctamente',
        'inserted': inserted,
        'stats': bloom_filter.get_stats()
    })


@app.route('/api/check', methods=['POST'])
def check_url():
    """Verificar si una URL está en el Bloom Filter"""
    global queries_made, positives_detected
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({'error': 'URL requerida'}), 400
    
    url = data['url'].strip()
    if not url:
        return jsonify({'error': 'URL no puede estar vacía'}), 400
    
    queries_made += 1
    is_possible = bloom_filter.possibly_contains(url)
    
    if is_possible:
        positives_detected += 1
    
    return jsonify({
        'url': url,
        'possibly_contains': is_possible,
        'message': 'URL posiblemente maliciosa' if is_possible else 'URL segura (no está en la blacklist)',
        'note': 'El Bloom Filter puede dar falsos positivos, pero nunca falsos negativos'
    })


@app.route('/api/reset', methods=['POST'])
def reset_filter():
    """Reiniciar el Bloom Filter"""
    global bloom_filter, urls_inserted, queries_made, positives_detected, USE_CPP
    
    data = request.get_json() or {}
    m = data.get('m', DEFAULT_M)
    k = data.get('k', DEFAULT_K)
    
    # Reiniciar según el tipo de filtro
    if USE_CPP:
        bloom_filter.reset(m, k)
    else:
        from bloom_filter import BloomFilter
        bloom_filter = BloomFilter(m, k)
    
    urls_inserted = 0
    queries_made = 0
    positives_detected = 0
    
    return jsonify({
        'message': 'Bloom Filter reiniciado',
        'config': {
            'm': m,
            'k': k
        },
        'stats': bloom_filter.get_stats()
    })


@app.route('/api/load-file', methods=['POST'])
def load_file():
    """Cargar URLs desde un archivo de texto"""
    global urls_inserted
    
    if 'file' not in request.files:
        return jsonify({'error': 'Archivo requerido'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'Archivo no seleccionado'}), 400
    
    try:
        content = file.read().decode('utf-8')
        urls = [line.strip() for line in content.split('\n') if line.strip()]
        
        inserted = 0
        for url in urls:
            bloom_filter.insert(url)
            inserted += 1
        
        urls_inserted += inserted
        
        return jsonify({
            'message': f'{inserted} URLs cargadas desde archivo',
            'inserted': inserted,
            'stats': bloom_filter.get_stats()
        })
    except Exception as e:
        return jsonify({'error': f'Error al procesar archivo: {str(e)}'}), 500


# ============================================
# RUTAS DE PÁGINAS Y ARCHIVOS ESTÁTICOS
# ============================================

@app.route('/')
def index():
    """Servir la página principal"""
    return send_from_directory('static', 'index.html')


# Flask automáticamente sirve archivos estáticos desde /static/
# No necesitamos una ruta catch-all adicional


# ============================================
# INICIO DEL SERVIDOR
# ============================================

if __name__ == '__main__':
    # Crear directorio static si no existe
    os.makedirs('static', exist_ok=True)
    
    print("🌼 Bloom Filter Web Interface")
    print("=" * 50)
    print(f"Configuración: m={DEFAULT_M}, k={DEFAULT_K}")
    print(f"Tasa de error estimada: ~1% para ~50,000 URLs")
    if USE_CPP:
        print("✅ Usando código C++ REAL del proyecto")
    else:
        print("📝 Usando implementación Python (fallback)")
    print("=" * 50)
    print("\nServidor iniciado en http://localhost:5000")
    print("Abre tu navegador y visita la URL anterior\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
