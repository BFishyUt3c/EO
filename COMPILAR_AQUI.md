# 🚀 Compilar bloom_service - Guía Rápida

## ✅ El CMakeLists.txt ya está configurado

Tu `CMakeLists.txt` ya incluye `bloom_service`. Solo necesitas compilar.

## 📋 Pasos en CLion (2 minutos)

### 1. Recargar CMake
- En CLion, presiona: **Ctrl+Shift+O** (o Tools → CMake → Reload CMake Project)
- Esto detectará el nuevo target `bloom_service`

### 2. Compilar
- En la barra superior, selecciona el target: **bloom_service**
- Presiona **Ctrl+F9** (o haz clic en el botón Build 🔨)
- Espera a que compile

### 3. Verificar
Deberías ver `bloom_service.exe` en la carpeta `build/`

## 🧪 Probar que Funciona

```bash
cd web_interface
python app.py
```

**Deberías ver:**
```
✅ Usando Bloom Filter C++ (código real del proyecto)
```

Si ves esto, ¡está usando TU código C++! 🎉

## ❓ Si no aparece bloom_service en CLion

1. Ve a: **File → Settings → Build, Execution, Deployment → CMake**
2. Haz clic en **"Reset Cache and Reload Project"**
3. Espera a que termine
4. Vuelve a intentar compilar

## 📝 Nota

- El ejecutable se creará en: `build/bloom_service.exe` (Windows) o `build/bloom_service` (Linux/Mac)
- Si no compilas, la interfaz web usará Python automáticamente (fallback)

