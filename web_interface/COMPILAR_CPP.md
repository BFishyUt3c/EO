# 🔨 Compilar el Código C++ para la Interfaz Web

Para que la interfaz web use tu código C++ real, necesitas compilar el servicio.

## Pasos

### 1. Compilar el Proyecto C++

```bash
cd build
cmake ..
make
```

O en Windows con Visual Studio:
```bash
cd build
cmake .. -G "Visual Studio 16 2019"
cmake --build . --config Release
```

### 2. Verificar que se Creó `bloom_service`

Deberías ver dos ejecutables:
- `bloom_filter` - El programa original de pruebas
- `bloom_service` - El servicio para la interfaz web (NUEVO)

### 3. Ejecutar la Interfaz Web

```bash
cd web_interface
python app.py
```

Si todo está bien, verás:
```
✅ Usando Bloom Filter C++ (código real del proyecto)
```

Si no encuentra el servicio, verás:
```
⚠️  No se pudo cargar el Bloom Filter C++
📝 Usando implementación Python como fallback
```

## Estructura

```
proyecto_bloom_filter/
├── src/
│   ├── BloomFilter.h          (modificado: agregadas funciones save/load)
│   ├── BloomFilter.cpp        (modificado: implementación save/load)
│   ├── main.cpp               (original, sin cambios)
│   └── bloom_service.cpp      (NUEVO: servicio para web)
├── build/
│   ├── bloom_filter           (ejecutable original)
│   └── bloom_service          (ejecutable para web)
└── web_interface/
    ├── app.py                 (modificado: usa C++ si está disponible)
    └── cpp_bloom_wrapper.py   (NUEVO: wrapper Python->C++)
```

## Notas

- El servicio C++ guarda el estado en `bloom_filter_state.bin`
- Si no compilas el servicio, la interfaz web usará Python automáticamente
- El código C++ es el MISMO que tu proyecto original, solo agregamos funciones de persistencia

