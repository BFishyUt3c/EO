# 🚀 Cómo Ejecutar la Aplicación en Cursor

## Opción 1: Usar la Terminal Integrada de Cursor (RECOMENDADO)

### Paso 1: Abrir la Terminal
1. En Cursor, presiona **`Ctrl + Ñ`** (o **`Ctrl + ~`** en algunos teclados)
2. O ve al menú: **Terminal → New Terminal**

### Paso 2: Navegar a la carpeta
En la terminal que se abrió, escribe:
```bash
cd web_interface
```

### Paso 3: Instalar dependencias (solo la primera vez)
```bash
python -m pip install -r requirements.txt
```

### Paso 4: Ejecutar la aplicación
```bash
python app.py
```

### Paso 5: Abrir en el navegador
- El servidor mostrará: `Servidor iniciado en http://localhost:5000`
- Abre tu navegador y ve a: **http://localhost:5000**

---

## Opción 2: Usar el Archivo .bat (MÁS FÁCIL)

### Simplemente haz doble clic en:
```
web_interface/EJECUTAR_AQUI.bat
```

Este archivo:
- ✅ Verifica que Python esté instalado
- ✅ Instala las dependencias automáticamente
- ✅ Inicia el servidor
- ✅ Abre el navegador automáticamente

---

## Opción 3: Desde el Explorador de Archivos

1. Abre el Explorador de Windows
2. Navega a: `C:\Users\Lenovo\CLionProjects\proyecto_bloom_filter\web_interface`
3. Haz doble clic en: **`EJECUTAR_AQUI.bat`**

---

## 📝 Comandos Rápidos (Copia y Pega)

Si ya tienes la terminal abierta en Cursor, copia y pega estos comandos uno por uno:

```bash
cd web_interface
python -m pip install -r requirements.txt
python app.py
```

---

## ⚠️ Si el servidor no inicia

1. Verifica que Python esté instalado:
   ```bash
   python --version
   ```

2. Si no funciona, prueba con:
   ```bash
   python3 --version
   ```
   o
   ```bash
   py --version
   ```

3. Asegúrate de estar en la carpeta correcta:
   ```bash
   pwd
   ```
   Debe mostrar: `...\proyecto_bloom_filter\web_interface`

---

## 🛑 Para Detener el Servidor

En la terminal donde está corriendo, presiona:
**`Ctrl + C`**

---

## ✅ Verificación Rápida

Cuando el servidor esté corriendo, verás algo como:
```
🌼 Bloom Filter Web Interface
==================================================
Configuración: m=500000, k=7
Tasa de error estimada: ~1% para ~50,000 URLs
==================================================

Servidor iniciado en http://localhost:5000
Abre tu navegador y visita la URL anterior
```

Si ves esto, ¡todo está funcionando! 🎉

