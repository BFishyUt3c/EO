# 🔨 Compilar bloom_service para la Interfaz Web

## Opción 1: Usar CLion (MÁS FÁCIL)

1. Abre el proyecto en CLion
2. Ve a: **File → Settings → Build, Execution, Deployment → CMake**
3. Asegúrate de que el target `bloom_service` esté en la lista
4. Haz clic en **Build** (o presiona `Ctrl+F9`)
5. Busca `bloom_service.exe` en la carpeta `build/`

## Opción 2: Compilar desde la Terminal

### Si tienes CMake en el PATH:

```bash
cd build
cmake ..
cmake --build . --target bloom_service
```

### Si tienes Visual Studio:

```bash
cd build
cmake .. -G "Visual Studio 16 2019"
cmake --build . --config Release --target bloom_service
```

### Compilación Manual (si no tienes CMake):

```bash
cd build
g++ -std=c++17 -I../src ../src/bloom_service.cpp ../src/BloomFilter.cpp -o bloom_service.exe
```

O con MSVC:
```bash
cd build
cl /EHsc /std:c++17 /I..\src ..\src\bloom_service.cpp ..\src\BloomFilter.cpp /Fe:bloom_service.exe
```

## Verificar Compilación

Después de compilar, verifica que existe:

```bash
Test-Path build\bloom_service.exe
```

Debería retornar `True`

## Ejecutar la Interfaz Web

Una vez compilado:

```bash
cd web_interface
python app.py
```

Deberías ver:
```
✅ Usando Bloom Filter C++ (código real del proyecto)
```

