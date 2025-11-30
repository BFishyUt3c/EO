@echo off
chcp 65001 >nul
cls
echo ═══════════════════════════════════════════════════════════
echo   🌼 BLOOM FILTER - INTERFAZ WEB
echo ═══════════════════════════════════════════════════════════
echo.

REM Cambiar al directorio del script
cd /d "%~dp0"

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python no está instalado o no está en el PATH
    echo.
    echo Por favor instala Python desde: https://www.python.org/downloads/
    echo Asegúrate de marcar "Add Python to PATH" durante la instalación
    echo.
    pause
    exit /b 1
)

echo ✅ Python encontrado
python --version
echo.

REM Verificar e instalar dependencias
echo 📦 Verificando dependencias...
python -m pip show Flask >nul 2>&1
if errorlevel 1 (
    echo Instalando Flask y flask-cors...
    python -m pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo ❌ ERROR: No se pudieron instalar las dependencias
        pause
        exit /b 1
    )
    echo ✅ Dependencias instaladas
) else (
    echo ✅ Dependencias ya instaladas
)
echo.

REM Iniciar servidor
echo ═══════════════════════════════════════════════════════════
echo   🚀 INICIANDO SERVIDOR
echo ═══════════════════════════════════════════════════════════
echo.
echo 📍 El servidor se iniciará en: http://localhost:5000
echo.
echo 💡 El navegador se abrirá automáticamente
echo 💡 Para detener el servidor, presiona Ctrl+C
echo.
echo ═══════════════════════════════════════════════════════════
echo.

REM Esperar un momento y abrir navegador
start "" "http://localhost:5000"

REM Ejecutar la aplicación
python app.py

pause

