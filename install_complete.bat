@echo off
echo ====================================
echo   Instalador Completo - Convertidor FLAC a ALAC
echo ====================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    echo.
    echo Opciones para instalar Python:
    echo 1. Descarga desde: https://www.python.org/downloads/
    echo 2. O usa winget: winget install Python.Python.3.12
    echo.
    pause
    exit /b 1
)

echo ✓ Python detectado correctamente.
echo.

REM Verificar si FFmpeg está instalado
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo FFmpeg no detectado. Intentando instalación automática...
    echo.
    
    REM Intentar instalar con winget
    echo Intentando instalar FFmpeg con winget...
    winget install Gyan.FFmpeg >nul 2>&1
    if errorlevel 1 (
        echo.
        echo No se pudo instalar automáticamente con winget.
        echo.
        echo === INSTALACIÓN MANUAL DE FFMPEG ===
        echo.
        echo Por favor sigue estos pasos:
        echo.
        echo 1. Ve a: https://www.gyan.dev/ffmpeg/builds/
        echo 2. Descarga "release builds" ^> "ffmpeg-release-essentials.zip"
        echo 3. Extrae el contenido a C:\ffmpeg
        echo 4. Agrega C:\ffmpeg\bin al PATH del sistema:
        echo    - Windows Key + X ^> Sistema ^> Configuración avanzada
        echo    - Variables de entorno ^> PATH ^> Nuevo ^> C:\ffmpeg\bin
        echo 5. Reinicia el terminal y ejecuta este script nuevamente
        echo.
        echo Alternativamente, puedes usar Chocolatey:
        echo    choco install ffmpeg
        echo.
        pause
        exit /b 1
    ) else (
        echo ✓ FFmpeg instalado con winget
        echo Reiniciando variables de entorno...
        
        REM Actualizar PATH en la sesión actual
        for /f "tokens=2*" %%a in ('reg query "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PATH 2^>nul') do set "SystemPath=%%b"
        for /f "tokens=2*" %%a in ('reg query "HKEY_CURRENT_USER\Environment" /v PATH 2^>nul') do set "UserPath=%%b"
        set "PATH=%SystemPath%;%UserPath%"
        
        REM Verificar nuevamente
        ffmpeg -version >nul 2>&1
        if errorlevel 1 (
            echo.
            echo FFmpeg instalado pero aún no disponible en PATH.
            echo Por favor reinicia este terminal y ejecuta el script nuevamente.
            pause
            exit /b 1
        ) else (
            echo ✓ FFmpeg ahora disponible
        )
    )
) else (
    echo ✓ FFmpeg detectado correctamente.
)

echo.

REM Crear entorno virtual si no existe
if not exist ".venv" (
    echo Creando entorno virtual de Python...
    python -m venv .venv
    if errorlevel 1 (
        echo ERROR: No se pudo crear el entorno virtual
        pause
        exit /b 1
    )
    echo ✓ Entorno virtual creado
)

REM Activar entorno virtual
echo Activando entorno virtual...
call .venv\Scripts\activate.bat

REM Instalar dependencias (si las hay)
if exist "requirements.txt" (
    echo Instalando dependencias de Python...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ADVERTENCIA: Algunas dependencias podrían no haberse instalado
    ) else (
        echo ✓ Dependencias instaladas
    )
)

echo.
echo ====================================
echo   ✓ INSTALACIÓN COMPLETADA EXITOSAMENTE
echo ====================================
echo.
echo Tu convertidor FLAC a ALAC está listo para usar!
echo.
echo PRÓXIMOS PASOS:
echo 1. Coloca tus archivos FLAC en la carpeta "Archivos_Flac"
echo 2. Ejecuta: convert.bat
echo    O manualmente: python flac_to_alac_converter.py
echo 3. Los archivos ALAC aparecerán en "Archivos_Alac"
echo.
echo COMANDOS ÚTILES:
echo   convert.bat                                      - Convertir todos los archivos
echo   python flac_to_alac_converter.py -f archivo.flac - Convertir archivo específico
echo   python flac_to_alac_converter.py --help          - Ver ayuda completa
echo.
echo Los logs de conversión se guardan en: conversion.log
echo.
pause