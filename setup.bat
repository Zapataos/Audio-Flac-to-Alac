@echo off
echo ====================================
echo   Instalador del Convertidor FLAC a ALAC
echo ====================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    echo Por favor instala Python desde: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Python detectado correctamente.
echo.

REM Verificar si FFmpeg está instalado
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo ADVERTENCIA: FFmpeg no está instalado o no está en el PATH
    echo.
    echo Para instalar FFmpeg:
    echo 1. Descarga FFmpeg desde: https://ffmpeg.org/download.html
    echo 2. Extrae el archivo a una carpeta (ej: C:\ffmpeg)
    echo 3. Agrega C:\ffmpeg\bin al PATH del sistema
    echo.
    echo Alternativamente, puedes instalar usando winget:
    echo    winget install Gyan.FFmpeg
    echo.
    echo O usando chocolatey:
    echo    choco install ffmpeg
    echo.
    pause
) else (
    echo FFmpeg detectado correctamente.
    echo.
)

REM Crear entorno virtual si no existe
if not exist ".venv" (
    echo Creando entorno virtual...
    python -m venv .venv
)

REM Activar entorno virtual
echo Activando entorno virtual...
call .venv\Scripts\activate.bat

REM Instalar dependencias (si las hay)
if exist "requirements.txt" (
    echo Instalando dependencias...
    pip install -r requirements.txt
)

echo.
echo ====================================
echo   Instalación completada
echo ====================================
echo.
echo Para usar el convertidor:
echo 1. Coloca tus archivos FLAC en la carpeta "Archivos_Flac"
echo 2. Ejecuta: python flac_to_alac_converter.py
echo 3. Los archivos ALAC se guardarán en "Archivos_Alac"
echo.
echo Comandos disponibles:
echo   python flac_to_alac_converter.py                    - Convertir todos los archivos
echo   python flac_to_alac_converter.py -f archivo.flac    - Convertir archivo específico
echo   python flac_to_alac_converter.py --help             - Ver ayuda completa
echo.
pause