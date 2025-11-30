# 🚀 Guía Rápida - Cómo Probar la Interfaz

## Paso 1: Verificar Python

Abre PowerShell o CMD y ejecuta:
```bash
python --version
```

Si no tienes Python instalado:
- Descarga Python desde: https://www.python.org/downloads/
- **IMPORTANTE**: Al instalar, marca la opción "Add Python to PATH"

## Paso 2: Instalar Dependencias

Abre PowerShell o CMD en la carpeta `web_interface` y ejecuta:

```bash
pip install -r requirements.txt
```

O si tienes Python 3 específicamente:
```bash
pip3 install -r requirements.txt
```

## Paso 3: Ejecutar la Aplicación

### Opción A: Usando el script automático (Windows)
Simplemente haz doble clic en:
```
web_interface/start.bat
```

### Opción B: Manualmente
En PowerShell o CMD, dentro de la carpeta `web_interface`:
```bash
python app.py
```

O si tienes Python 3:
```bash
python3 app.py
```

## Paso 4: Abrir en el Navegador

Una vez que veas el mensaje:
```
Servidor iniciado en http://localhost:5000
```

Abre tu navegador y visita:
```
http://localhost:5000
```

## 🎯 Prueba Rápida

1. **Insertar una URL**: 
   - Escribe: `http://phishing-bank-update.xyz`
   - Haz clic en "Insertar"

2. **Consultar la misma URL**:
   - Escribe: `http://phishing-bank-update.xyz`
   - Haz clic en "Consultar"
   - Debería aparecer: ⚠️ URL Posiblemente Maliciosa

3. **Consultar una URL diferente**:
   - Escribe: `https://www.google.com`
   - Haz clic en "Consultar"
   - Debería aparecer: ✅ URL Segura

## ❌ Problemas Comunes

### "Python no se reconoce"
- Instala Python desde python.org
- Asegúrate de marcar "Add Python to PATH" durante la instalación
- Reinicia PowerShell/CMD después de instalar

### "No module named 'flask'"
- Ejecuta: `pip install -r requirements.txt`

### "Puerto 5000 ya en uso"
- Cierra otras aplicaciones que usen el puerto 5000
- O cambia el puerto en `app.py` (línea 194): `app.run(..., port=5001)`

### La página no carga
- Verifica que el servidor esté corriendo (deberías ver mensajes en la consola)
- Asegúrate de usar `http://localhost:5000` (no `https://`)

## 📞 ¿Necesitas Ayuda?

Si tienes problemas, verifica:
1. ✅ Python está instalado: `python --version`
2. ✅ Estás en la carpeta correcta: `web_interface`
3. ✅ Las dependencias están instaladas: `pip list | findstr Flask`
4. ✅ El servidor está corriendo (deberías ver mensajes en la consola)

