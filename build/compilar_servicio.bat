@echo off
echo Compilando bloom_service...
echo.

REM Intentar encontrar el compilador
where cl >nul 2>&1
if %errorlevel% == 0 (
    echo Usando MSVC (cl.exe)
    cl /EHsc /std:c++17 /I..\src ..\src\bloom_service.cpp ..\src\BloomFilter.cpp /Fe:bloom_service.exe /link
    goto :end
)

where g++ >nul 2>&1
if %errorlevel% == 0 (
    echo Usando g++
    g++ -std=c++17 -I../src ../src/bloom_service.cpp ../src/BloomFilter.cpp -o bloom_service.exe
    goto :end
)

echo ERROR: No se encontró compilador (cl.exe o g++)
echo.
echo Opciones:
echo 1. Abre CLion y compila el proyecto
echo 2. O ejecuta manualmente:
echo    cd build
echo    cmake ..
echo    make
pause
exit /b 1

:end
if exist bloom_service.exe (
    echo.
    echo ✅ Compilación exitosa!
    echo bloom_service.exe creado en: %CD%
) else (
    echo.
    echo ❌ Error en la compilación
)
pause

