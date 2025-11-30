# 🌼 Bloom Filter - Interfaz Web

Interfaz web moderna para interactuar con el Bloom Filter implementado en Python. Esta interfaz replica la funcionalidad del código C++ original y proporciona una experiencia de usuario intuitiva.

## 🚀 Características

- ✅ **Insertar URLs**: Agrega URLs individuales o carga desde archivo
- 🔍 **Consultar URLs**: Verifica si una URL está en la blacklist
- 📊 **Estadísticas en Tiempo Real**: Visualiza el estado del filtro
- 📜 **Historial de Consultas**: Mantiene un registro de las consultas realizadas
- ⚙️ **Configuración Flexible**: Ajusta los parámetros m y k del filtro
- 🎨 **Interfaz Moderna**: Diseño responsive y fácil de usar

## 📋 Requisitos

- Python 3.7 o superior
- pip (gestor de paquetes de Python)

## 🔧 Instalación

1. **Instalar dependencias**:
```bash
cd web_interface
pip install -r requirements.txt
```

## ▶️ Ejecución

1. **Iniciar el servidor**:
```bash
python app.py
```

2. **Abrir en el navegador**:
   - Visita: `http://localhost:5000`
   - La interfaz se cargará automáticamente

## 📖 Uso

### Insertar URLs

1. **URL Individual**: 
   - Ingresa una URL en el campo "Insertar URLs"
   - Haz clic en "Insertar"

2. **Desde Archivo**:
   - Haz clic en "📁 Cargar desde archivo"
   - Selecciona un archivo `.txt` con una URL por línea

### Consultar URLs

1. Ingresa una URL en el campo "Consultar URL"
2. Haz clic en "Consultar"
3. El resultado mostrará si la URL es:
   - ✅ **Segura**: No está en la blacklist
   - ⚠️ **Posiblemente Maliciosa**: Podría estar en la blacklist (puede ser falso positivo)

### Configuración

- **Tamaño del filtro (m)**: Número de bits del filtro
- **Número de hashes (k)**: Número de funciones hash utilizadas
- **Reiniciar**: Elimina todas las URLs y reinicia el filtro con nuevos parámetros

## 📊 Parámetros Recomendados

Para una tasa de error del ~1%:
- **m** = n × 10 (donde n es el número esperado de URLs)
- **k** = 7

Ejemplo: Para 50,000 URLs:
- m = 500,000
- k = 7

## 🔌 API Endpoints

La aplicación expone los siguientes endpoints REST:

- `GET /api/stats` - Obtener estadísticas del filtro
- `POST /api/insert` - Insertar una URL
- `POST /api/insert-batch` - Insertar múltiples URLs
- `POST /api/check` - Consultar una URL
- `POST /api/reset` - Reiniciar el filtro
- `POST /api/load-file` - Cargar URLs desde archivo

## 📝 Notas Importantes

⚠️ **Falsos Positivos**: El Bloom Filter puede indicar que una URL está en la blacklist cuando en realidad no lo está. Esto es normal y esperado.

✅ **Sin Falsos Negativos**: Si el filtro dice que una URL NO está, puedes estar seguro de que no está en la blacklist.

## 🎨 Estructura del Proyecto

```
web_interface/
├── app.py                 # Servidor Flask y API
├── bloom_filter.py        # Implementación del Bloom Filter
├── requirements.txt       # Dependencias Python
├── static/
│   ├── index.html        # Interfaz HTML
│   ├── styles.css        # Estilos CSS
│   └── app.js            # Lógica JavaScript
└── README.md             # Este archivo
```

## 🔄 Comparación con C++

Esta implementación en Python replica la lógica exacta del código C++:
- Mismo algoritmo de double hashing
- Misma estructura de datos (array de bits)
- Mismos parámetros y comportamiento

La diferencia principal es que esta versión es accesible vía web y más fácil de usar para pruebas y demostraciones.

## 👥 Autores

Basado en el proyecto original de:
- Diego Alarcon
- Valentino Contreras
- Lucia Castro
- Benjamin Suarez

